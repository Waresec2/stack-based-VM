def main():
    n = int(input("How many fibonacci numbers would you like to calculate? "))
    fib_dex = []

    def fib(n):
        n -= 1
        count = 1
        fib_dex.insert(0, 0)
        fib_dex.insert(1, 1)

        if n <= 1:
            print("NOTE: Your seleciton for n should be > 1\n")
            if n == 1:
                print("Sequence: n = 1 - " + fib_dex[1])
            else:
                print("Sequence: n < 1 - " + fib_dex[0])
            exit(1)

        while count <= n:
            fib_dex.insert(count+1, fib_dex[count-1] + fib_dex[count])
            count += 1
        return fib_dex

    print(fib(n))


if __name__ == "__main__":
    main()
