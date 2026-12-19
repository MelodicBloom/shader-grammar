"""Specification-only numerical checks; not browser or renderer validation."""
import math,json,pathlib
root=pathlib.Path(__file__).parent
config=json.loads((root/'parameters.json').read_text())
PI=math.pi;TAU=2*PI

def surface(u,v,E,n,T,phi):
 R=.76+.12*E+.09*math.sin(n*u+phi);a=.22+.07*E;b=.72*a
 alpha=PI*T*math.sin(2*u+phi);C=math.cos(alpha);S=math.sin(alpha)
 qr=C*a*math.cos(v)-S*b*math.sin(v);qz=S*a*math.cos(v)+C*b*math.sin(v)
 h=.055*E*math.sin(n*u+phi);r=R+qr
 return (r*math.cos(u),r*math.sin(u),h+qz)

def derivatives(u,v,E,n,T,phi):
 a=.22+.07*E;b=.72*a;alpha=PI*T*math.sin(2*u+phi);C=math.cos(alpha);S=math.sin(alpha)
 qr=C*a*math.cos(v)-S*b*math.sin(v);qz=S*a*math.cos(v)+C*b*math.sin(v)
 R=.76+.12*E+.09*math.sin(n*u+phi);r=R+qr
 alphau=2*PI*T*math.cos(2*u+phi);Ru=.09*n*math.cos(n*u+phi);hu=.055*E*n*math.cos(n*u+phi)
 ru=Ru-alphau*qz;qrv=-a*C*math.sin(v)-b*S*math.cos(v);qzv=-a*S*math.sin(v)+b*C*math.cos(v)
 return ((ru*math.cos(u)-r*math.sin(u),ru*math.sin(u)+r*math.cos(u),hu+alphau*qr),(qrv*math.cos(u),qrv*math.sin(u),qzv))

def norm(x):return math.sqrt(sum(a*a for a in x))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def rotate(p,x,y,z):
 x,y,z=[a*PI/180 for a in (x,y,z)]
 X,Y,Z=p;Y,Z=Y*math.cos(x)-Z*math.sin(x),Y*math.sin(x)+Z*math.cos(x)
 X,Z=X*math.cos(y)+Z*math.sin(y),-X*math.sin(y)+Z*math.cos(y)
 return (X*math.cos(z)-Y*math.sin(z),X*math.sin(z)+Y*math.cos(z),Z)

max_seam=max_derivative=max_rotation=0.;min_jacobian=1e9;count=0;epsilon=1e-6
states=[(.65,6,.38,0),(.9,9,.72,PI/2),(.35,4,.18,PI)]+[(E,n,T,.63) for E in [0,1] for n in [3,12] for T in [0,1]]
for E,n,T,phase in states:
 for i in range(32):
  u=TAU*i/32
  for j in range(16):
   v=TAU*j/16;p=surface(u,v,E,n,T,phase);count+=1
   max_seam=max(max_seam,norm(sub(p,surface(u+TAU,v,E,n,T,phase))),norm(sub(p,surface(u,v+TAU,E,n,T,phase))))
   du,dv=derivatives(u,v,E,n,T,phase);min_jacobian=min(min_jacobian,norm(cross(du,dv)))
   fu=tuple(a/(2*epsilon) for a in sub(surface(u+epsilon,v,E,n,T,phase),surface(u-epsilon,v,E,n,T,phase)))
   fv=tuple(a/(2*epsilon) for a in sub(surface(u,v+epsilon,E,n,T,phase),surface(u,v-epsilon,E,n,T,phase)))
   max_derivative=max(max_derivative,norm(sub(du,fu)),norm(sub(dv,fv)))
   other=surface(u+.217,v+.398,E,n,T,phase)
   max_rotation=max(max_rotation,abs(norm(sub(p,other))-norm(sub(rotate(p,52,-18,16),rotate(other,52,-18,16)))))
   assert math.hypot(*p[:2])>=.45+.05*E-1e-12

E=.65;a=.22+.07*E;b=.72*a;u=PI/8
support=lambda T:math.sqrt(a*a*math.cos(PI*T*math.sin(2*u))**2+b*b*math.sin(PI*T*math.sin(2*u))**2)
support_delta=abs(support(0)-support(.38))
assert max_seam<1e-10 and max_derivative<1e-7 and max_rotation<1e-10 and min_jacobian>0 and support_delta>.01
for fixture in config['fixtures']:
 for k,v in fixture.items():
  if k=='id':continue
  key={'distance':'distance'}.get(k,k);constraint=config['parameters'][key]
  assert v>=constraint.get('min',-math.inf)
  assert v<constraint['maxExclusive'] if 'maxExclusive' in constraint else v<=constraint.get('max',math.inf)
report={'scope':'Numerical verification of draft formulas only; no shader/browser/hardware/user-study validation','samples':count,'states':len(states),'checksPassed':['u/v periodic closure','analytic derivative versus central differences','nonzero sampled Jacobian','radial lower bound','rigid pairwise distance invariance','parameterization-independent true torsion','fixture bounds'],'maxSeamError':max_seam,'maxDerivativeError':max_derivative,'maxPairDistanceError':max_rotation,'minSampledJacobianNorm':min_jacobian,'radialSupportChangeAtFixedU':support_delta}
(root/'formula-checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
