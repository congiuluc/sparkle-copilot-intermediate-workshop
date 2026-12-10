namespace CapacityOrders;

public static class LegacyBilling
{
    // Confirm changes to this calculation with Billing.
    public static double Calc2(int bw, double p, string c, int t, bool s, bool m)
    {
        double r = bw * p;
        if (t > 6) r -= r * 0.015 * (t / 12);
        double x = s ? 2500 + Math.Max(0, bw - 100) * 12.5 : 0;
        double total = r * t + x;
        if (c.StartsWith("IT", StringComparison.Ordinal)) total *= 1.22;
        if (m && t >= 36) total -= Math.Min(total * 0.03, 5000);
        return Math.Max(0, Math.Round(total, 2));
    }
}
