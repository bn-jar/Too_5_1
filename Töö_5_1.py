
# 19. Alg- ja kordarvud
def is_prime(n: int) -> bool:
    if (n < 2 or n > 1000):
        return False

    s = [True] * (n + 1)
    s[0] = s[1] = False

    for i in range(2, int(n ** 0.5) + 1):
        if (s[i]):
            for j in range(i * i, n + 1, i):
                s[j] = False
    return s[n]

# 21. Parooli kontroll
def password_check(pw: str) -> list[str]:
    problems: list[str] = []
    if (len(pw) < 8):
        problems.append("vahemalt 8 marki")
    has_upper = False
    has_lower = False
    has_num = False
    for c in pw:
        if (c.isupper()):
            has_upper = True
        if (c.islower()):
            has_lower = True
        if (c.isnumeric()):
            has_num = True

    if (not has_upper):
        problems.append("suur taht")
    if (not has_lower):
        problems.append("vaike taht")
    if (not has_num):
        problems.append("number")
    return problems

print(password_check("tere12"))
print(password_check("Tere2026!"))
print(password_check("Teretere!"))

# 22. Fibonacci jada
def fibonacci(total: int) -> list[int]:
    nums: list[int] = [0, 1]
    for i in range(total - 2):
        nums.append(nums[i] + nums[i + 1])
    return nums

print(fibonacci(9))
print(fibonacci(15))

def gcd(first: int, second: int) -> int:
    return 0