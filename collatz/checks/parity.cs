// Integer certificate for the weighted parity bound in Note 025.
// PowerShell 7, from the repository root:
//   Add-Type -Path ./collatz/checks/parity.cs -CompilerOptions '/optimize+'
//   [ParityCertificate]::Main()
// Uses one thread and two 32 MiB arrays. No files or network access at runtime.
using System;
using System.Numerics;

public static class ParityCertificate
{
    const int M = 4096;                // A modulo M,  B modulo 2M
    const int Q = M / 2;              // B = 3^j,  j modulo Q
    const int Size = M * Q;
    const int Rounds = 179;
    const int Scale = 1000000;
    const int RhoScaled = 3452500;     // rho = 1381/400

    // A fast construction of the candidate vector. The separate verification
    // below evaluates the original transition formula for both possible lifts.
    static int[] Candidate(int[] powers)
    {
        int[] v = new int[Size], next = new int[Size];
        for (int i = 0; i < Size; ++i) v[i] = 100000000;
        checked
        {
            for (int step = 0; step < Rounds; ++step)
            {
                for (int j = 0; j < Q; ++j)
                {
                    int jp = (j + 1) % Q, jm = (j + Q - 1) % Q;
                    int c = (1 + powers[j]) / 2, f = (1 + powers[jm]) / 2;
                    for (int t = 0; t < Q; ++t)
                    {
                        int i = j * M + 2 * t;
                        int a = j * M + t, b = j * M + (3 * t + c) % M;
                        int d = jp * M + (3 * t + 2) % M, e = jm * M + (t + f) % M;
                        // Adding M to the lift of A flips bit Q in both children.
                        long even = Math.Max(64L * v[a] + 169L * v[b],
                                             64L * v[a ^ Q] + 169L * v[b ^ Q]);
                        long odd = Math.Max(104L * v[d] + 104L * v[e],
                                            104L * v[d ^ Q] + 104L * v[e ^ Q]);
                        next[i] = (int)(even / 221);
                        next[i + 1] = (int)(odd / 221);
                    }
                }
                int[] tmp = v;
                v = next;
                next = tmp;
            }
        }
        return v;
    }

    // For this lift of A, sum 64*(13/8)^(u+v) times the child entries.
    static long Lift(int A, int j, int[] powers, int[] witness)
    {
        checked
        {
            long total = 0;
            for (int u = 0; u <= 1; ++u)
            {
                int v = (A - u) & 1;
                int jp = (j + v - u + Q) % Q;
                int numerator = (v == 1 ? 3 : 1) * A + v + powers[jp] * u;
                if ((numerator & 1) != 0) throw new Exception("Nonintegral child");
                int ap = (numerator / 2) % M;
                long weight = (u == 0 ? 8 : 13) * (v == 0 ? 8 : 13);
                total += weight * witness[jp * M + ap];
            }
            return total;
        }
    }

    static void Verify(int[] powers, int[] witness)
    {
        long maxCeiling = 0;
        int minimum = int.MaxValue, maximum = 0;
        checked
        {
            for (int j = 0; j < Q; ++j)
            {
                for (int a = 0; a < M; ++a)
                {
                    int value = witness[j * M + a];
                    if (value <= 0) throw new Exception("Nonpositive witness");
                    minimum = Math.Min(minimum, value);
                    maximum = Math.Max(maximum, value);
                    long image = Math.Max(Lift(a, j, powers, witness),
                                          Lift(a + M, j, powers, witness));
                    long den = 64L * value;
                    if (image * Scale > RhoScaled * den)
                        throw new Exception("Failed row at a=" + a + ", j=" + j);
                    maxCeiling = Math.Max(maxCeiling, (image * Scale + den - 1) / den);
                }
            }
        }
        if (maximum >= 2L * minimum) throw new Exception("Witness spread exceeds bound");
        Console.WriteLine("States checked = " + Size);
        Console.WriteLine("Witness range = [" + minimum + ", " + maximum + "]");
        Console.WriteLine("Ceiling of maximum ratio times 1000000 = " + maxCeiling);
    }

    static void CheckExponents()
    {
        // log2(3) < 485/306, log2(1381/400) < 2054/1149,
        // log2(13/8) > 325/464. Also check the single-orbit induction.
        if (BigInteger.Pow(3, 306) >= (BigInteger.One << 485) ||
            BigInteger.Pow(1381, 1149) >= (BigInteger.Pow(400, 1149) << 2054) ||
            BigInteger.Pow(13, 464) <= (BigInteger.One << 1717) ||
            BigInteger.Pow(271, 10000) >=
                ((BigInteger.Pow(171, 6309) * BigInteger.Pow(100, 3691)) << 9500) ||
            6309L * 485 >= 10000L * 306)
            throw new Exception("Failed logarithm comparison");
        checked
        {
            // Threshold for simultaneous non-descent.
            if (10000L * (2054L * 485 * 464 - 2L * 306 * 325 * 1149)
                >= 9038L * 1149 * 485 * 464)
                throw new Exception("Failed non-descent comparison");
            // Orbit estimates. h, theta and target are scaled by 10^6,
            // 10^5 and 10^5, respectively.
            TestOrbit(950000, 61503, 92610);
            TestOrbit(905947, 63017, 90487);
        }
    }

    static void TestOrbit(long h, long theta, long target)
    {
        checked
        {
            if (h * theta * 485 >= target * 1000000 * 306 ||
                2054L * 100000 * 464 - 2L * theta * 325 * 1149 >= target * 1149 * 464)
                throw new Exception("Failed orbit exponent comparison");
        }
    }

    public static void Main()
    {
        CheckExponents();
        int[] powers = new int[Q];
        powers[0] = 1;
        for (int j = 1; j < Q; ++j) powers[j] = 3 * powers[j - 1] % (2 * M);
        if (3 * powers[Q - 1] % (2 * M) != 1) throw new Exception("Invalid period");
        Verify(powers, Candidate(powers));
        Console.WriteLine("PASS");
    }
}
