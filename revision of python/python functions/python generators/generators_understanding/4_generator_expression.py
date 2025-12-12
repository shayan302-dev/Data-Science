gen_exp = (x * x for x in range(5))
for i in gen_exp:
    print(i)

print()

gen_exps = sum(x * x for x in range(5))
print(gen_exps)