def main():
    # Simple fibonacci sequence program, for a given n (n > 1)
    n = 10
    a = 0
    b = 1
    count = 0

    while count < n:
        tmp = a + b
        a = b
        b = tmp
        print(tmp)
        count += 1

    print("\n")
    print(a)


if __name__ == "__main__":
    main()
