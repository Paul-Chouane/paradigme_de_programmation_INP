from math import factorial


def my_enumerate(s):
	i = 0
	for elem in s:
		yield i, elem
		i += 1

def repeat(elem, n):
	for i in range(n):
		yield elem

def my_zip(s1, s2):
	it2 = iter(s2)
	try :
		for elem1 in s1:
			yield elem1, next(it2)
	except StopIteration:
		return

def my_map(f, seq):
	return [f(i) for i in seq]

def au_cube(liste):
	return my_map(lambda x: x**3, liste)

def est_paire(liste):
	return my_map(lambda x: x%2==0, liste)

def map_factoriel(liste):
	return my_map(factorial, liste)




if __name__=="__main__":
	print(au_cube([1, 2, 3, 4, 5, 6]))
	print(est_paire([1, 2, 3, 4, 5, 6]))
	print(map_factoriel([1, 2, 3, 4, 5, 6]))