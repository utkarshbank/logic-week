from pyswip import Prolog

prolog = Prolog()
prolog.consult("kb.pl")

print("parent(tom, bob):", bool(list(prolog.query("parent(tom, bob)"))))
print("grandparent(tom, ann):", bool(list(prolog.query("grandparent(tom, ann)"))))
print("grandparent(X, jim):", list(prolog.query("grandparent(X, jim)")))
print("ancestor(tom, jim):", bool(list(prolog.query("ancestor(tom, jim)"))))
print("all children of tom:", list(prolog.query("parent(tom, X)")))
