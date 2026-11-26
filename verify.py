from math import prod, isqrt

def divisors(n):
    a=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return a+[n//d for d in reversed(a) if d*d<n]

def exponent_words(rem, cap, prefix=()):
    if rem==1:
        yield prefix
    for f in divisors(rem):
        if 2<=f<=cap:
            yield from exponent_words(rem//f,f,prefix+(f-1,))

k=1680
a=divisors(k)
for m in range(1,k):
    assert all(p<=q for p,q in zip(a,divisors(m))),m
primes=(2,3,5,7,11,13,17)
words=list(exponent_words(k,k))
assert max(map(len,words))<=len(primes)
best,exp=min((prod(p**e for p,e in zip(primes,w)),w) for w in words)
assert (best,exp)==(2205403200,(6,4,2,1,1,1,1))
assert prod(e+1 for e in exp)==k
witness=232792560
assert witness<best and divisors(witness)[18]==19 and divisors(best)[18]==20
print("k membership verified against all 1679 smaller integers;",
      len(words),"exponent patterns; least number =",best,"; 19th divisor comparison 20 > 19.")
