"""Finite charged-harmonic and CP-instrument checks using exact Haar moments.

No Jacobi recurrence is used to compute the tested projection. Floating-point
linear algebra evaluates the exact moment matrices; the proof is analytical.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from math import factorial, lgamma
from pathlib import Path
import numpy as np
import scipy
from scipy.linalg import null_space
from check_pure_filter import coherent, occupations
from check_joint_return import annihilators

TOLERANCE = 3e-10


def shift(a, i):
    x = list(a)
    x[i] += 1
    return tuple(x)


def inner(left, right, d):
    """E[conjugate(z^a zbar^b) z^c zbar^e], exactly before division."""
    a, b = left
    c, e = right
    hol = tuple(x+y for x,y in zip(b,c))
    anti = tuple(x+y for x,y in zip(a,e))
    if hol != anti:
        return 0.0
    numerator = factorial(d-1)
    for power in hol:
        numerator *= factorial(power)
    return numerator / factorial(d-1+sum(hol))


def basis(d, n, m):
    return [(a,b) for a in occupations(n,d) for b in occupations(m,d)]


def gram(left, right, d):
    return np.array([[inner(a,b,d) for b in right] for a in left])


def parameters(d,n,m):
    top = np.exp(lgamma(d+n-1)+lgamma(d+m-1)-lgamma(d-1)-lgamma(d+n+m-1))
    retained = 1-(n+d-1)*(m+d-1)/((n+m+d-1)*(n+m+d))
    return float(top),float(retained)


def harmonic_check(d,n,m):
    monomials=basis(d,n,m)
    metric=gram(monomials,monomials,d)
    if n and m:
        residual=basis(d,n-1,m-1)
        index={term:row for row,term in enumerate(residual)}
        laplacian=np.zeros((len(residual),len(monomials)))
        for col,(a,b) in enumerate(monomials):
            for i in range(d):
                if a[i] and b[i]:
                    aa,bb=list(a),list(b)
                    aa[i]-=1
                    bb[i]-=1
                    laplacian[index[(tuple(aa),tuple(bb))],col]+=a[i]*b[i]
        top_basis=null_space(laplacian)
    else:
        top_basis=np.eye(len(monomials))
    values,vectors=np.linalg.eigh(top_basis.T@metric@top_basis)
    assert values[0]>0
    top_basis=top_basis@(vectors/np.sqrt(values))
    retained_operator=np.zeros_like(metric)
    for i in range(d):
        for j in range(d):
            multiplied=[(shift(a,i),shift(b,j)) for a,b in monomials]
            cross=gram(monomials,multiplied,d)
            retained_operator+=cross.T@np.linalg.solve(metric,cross)
    top,retained=parameters(d,n,m)
    error=float(np.linalg.norm(top_basis.T@retained_operator@top_basis
                              -retained*np.eye(top_basis.shape[1]),ord=2))
    # Independently find the traceless input sector in occupation coordinates.
    left,right=occupations(n,d),occupations(m,d)
    if n and m:
        a=annihilators(d,left,occupations(n-1,d))
        b=annihilators(d,right,occupations(m-1,d))
        contraction=sum(np.kron(a[i],b[i]) for i in range(d))
        tensor_top=null_space(contraction)
    else:
        tensor_top=np.eye(len(left)*len(right))
    rng=np.random.default_rng(11117+100*d+10*n+m)
    weight_errors=[]
    for _ in range(3):
        psi=rng.normal(size=d)+1j*rng.normal(size=d)
        psi/=np.linalg.norm(psi)
        sample=np.kron(coherent(psi,left),coherent(psi.conj(),right))
        weight_errors.append(abs(np.linalg.norm(tensor_top.T@sample)**2-top))
    row={'d':d,'n':n,'m':m,'amplitude_dimension':len(monomials),
         'top_dimension':top_basis.shape[1],'retained_fraction':retained,
         'top_scalar_operator_error':error,
         'occupation_top_weight_error':float(max(weight_errors))}
    assert max(error,*weight_errors)<TOLERANCE,row
    return row


def averaged_performance(kraus,d,n,m):
    """Exact-moment integration of arbitrary finite Kraus maps."""
    source=basis(d,n,m)
    source_metric=gram(source,source,d)
    factors=[]
    for a,b in source:
        denominator=1
        for x in a+b:
            denominator*=factorial(x)
        factors.append(np.sqrt(factorial(n)*factorial(m)/denominator))
    factors=np.array(factors)
    target=basis(d,n+1,m+1)
    target_index={term:i for i,term in enumerate(target)}
    target_metric=gram(target,target,d)
    success=fidelity=0.0
    for operator in kraus:
        amplitudes=operator*factors
        success+=float(np.einsum('ij,jk,ik->',amplitudes.conj(),source_metric,amplitudes).real)
        overlap=np.zeros(len(target),complex)
        for column,(a,b) in enumerate(source):
            # Homogenize vacuum amplitude with sum_i |psi_i|^2=1.
            for i in range(d):
                overlap[target_index[(shift(a,i),shift(b,i))]]+=amplitudes[0,column]
            # <chi|b> contributes conjugate(psi_i) psi_j to output (i,j).
            for i in range(d):
                for j in range(d):
                    overlap[target_index[(shift(a,j),shift(b,i))]]+=amplitudes[1+i*d+j,column]
        fidelity+=float(np.vdot(overlap,target_metric@overlap).real/2)
    return success,fidelity


def instrument_checks(d,n,m,rng):
    outdim=1+d*d
    indim=len(occupations(n,d))*len(occupations(m,d))
    instruments=[]
    for number in [1,3]:
        ops=[rng.normal(size=(outdim,indim))+1j*rng.normal(size=(outdim,indim))
             for _ in range(number)]
        effect=sum(a.conj().T@a for a in ops)
        scale=np.sqrt(.8/np.linalg.eigvalsh(effect)[-1])
        instruments.append((f'random_{number}_kraus',[scale*a for a in ops]))
    if n and m:
        left,right=occupations(n,d),occupations(m,d)
        lr,rr=occupations(n-1,d),occupations(m-1,d)
        a,b=annihilators(d,left,lr),annihilators(d,right,rr)
        extraction=[np.kron(x,y) for x in a for y in b]
        contraction=sum(extraction[i*d+i] for i in range(d))
        target_map=np.vstack([contraction,*extraction])/np.sqrt(2*n*m)
        values,vectors=np.linalg.eigh(target_map.T@target_map)
        polar=target_map@((vectors/np.sqrt(values))@vectors.T)
        exact=target_map/np.sqrt(values[-1])
        envdim=len(lr)*len(rr)
        for name,op in [('exact_filter',exact),('deterministic_polar',polar)]:
            shaped=op.reshape(outdim,envdim,indim)
            instruments.append((name,[shaped[:,e,:] for e in range(envdim)]))
    rows=[]
    top,retained=parameters(d,n,m)
    for name,kraus in instruments:
        effect=sum(a.conj().T@a for a in kraus)
        physical=float(max(0,np.linalg.eigvalsh(effect)[-1]-1))
        p,f=averaged_performance(kraus,d,n,m)
        bound=(.5+np.sqrt(retained)/2)*p+np.sqrt(max(0,1-top)*p)
        excess=max(0,f-bound)
        assert physical<TOLERANCE and excess<TOLERANCE
        assert -TOLERANCE<=f<=p+TOLERANCE
        if name=='exact_filter':
            assert abs(f-p)<TOLERANCE
        if name=='deterministic_polar':
            assert abs(p-1)<TOLERANCE
            assert f>=n*m/(n*m+(d-1)/4)-TOLERANCE
        rows.append({'d':d,'n':n,'m':m,'instrument':name,'average_success':p,
                     'unnormalized_fidelity':f,'converse_bound':float(bound),
                     'converse_excess':float(excess),'physical_effect_excess':physical})
    return rows


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).parent/'results'/'unequal_converse.json')
    args=parser.parse_args()
    cases=[(2,0,0),(2,1,0),(2,0,2),(2,2,1),(2,1,3),(2,3,2),(2,3,3),
           (3,2,1),(3,1,2),(3,3,1),(3,2,2),(3,3,2),(4,2,1),(4,1,2)]
    harmonics=[harmonic_check(*case) for case in cases]
    rng=np.random.default_rng(522730)
    instruments=[]
    for case in [(2,0,0),(2,2,0),(2,2,1),(2,1,3),(2,2,2),(3,2,1),(3,1,2),(4,1,1)]:
        instruments.extend(instrument_checks(*case,rng))
    report={'seed':522730,'numpy_version':np.__version__,'scipy_version':scipy.__version__,
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'tolerance':TOLERANCE,'harmonic_cases':harmonics,'instrument_cases':instruments,
            'scope':'Exact Haar moments with floating-point linear algebra; complete tested top sectors and finite physical instruments. Not an asymptotic proof or exhaustive processor search.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+'\n')
    largest=max(max(x['top_scalar_operator_error'],x['occupation_top_weight_error']) for x in harmonics)
    print(f'PASS: {len(harmonics)} complete charged sectors and {len(instruments)} CP instruments; largest harmonic residual {largest:.3g}.')
    print(args.output)


if __name__=='__main__':
    main()
