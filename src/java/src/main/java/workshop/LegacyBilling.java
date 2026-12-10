package workshop;

public class LegacyBilling {
    // Confirm changes to this calculation with Billing.
    public static double calc2(int bw, double p, String c, int t, boolean s, boolean m) {
        double r = bw * p;
        if (t > 6) r -= r * 0.015 * (t / 12);
        double x = s ? 2500 + Math.max(0, bw - 100) * 12.5 : 0;
        double total = r * t + x;
        if (c.startsWith("IT")) total *= 1.22;
        if (m && t >= 36) total -= Math.min(total * 0.03, 5000);
        return Math.max(0, Math.rint(total * 100) / 100);
    }
}
