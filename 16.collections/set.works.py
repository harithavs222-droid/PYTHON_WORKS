st={10,20,1,20,1,2,}

# not orderd
# duplicates not allowed
# mutable but not upate with set take another set
print(st)

""" methods """

"union"
"inter section"
"differance"
"superset"
"subset"

set_a ={10,20,30,40,}
set_b={30,40,100,200}

union_set = set_a.union(set_b)
print("union_set",union_set)

intersection_set =set_a.intersection(set_b)
print("intersection",intersection_set)

difference_set=set_a.difference(set_b)
print("difference",difference_set)


print(set_a.issuperset(set_b))
print(set_b.issubset(set_a))



magazine="panamacanal"
note="man"

for ch in note:
    if ch not in magazine:
        print("not a ransome note")
        break
else:
     print("its ransome note")


magazine_set=set(magazine)
note_set = set(note)
print(note_set.issubset(magazine_set))