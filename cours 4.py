def p3p(liste):
	if len(liste)==0:
		return 1
	p, *r = liste
	if p%2:
		return p3p(r)
	return (p**3) * p3p(r)

print(p3p([2,1,3,4,5]))
print(p3p([]))

def p3p(liste):
	prod = 1
	for e in liste:
		if not e%2:
			prod *= e**3
	return prod

print(p3p([2,1,3,4,5]))
print(p3p([]))

def p3p(liste):
	return [(e**3) for e in liste if not e%2]

print(p3p([2,1,3,4,5]))
print(p3p([]))

def my_range(begin, end, step):
	i = begin
	while i < end:
		yield i
		i += step

for i in my_range(1,9,2):
	print(i)

