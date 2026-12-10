namespace CapacityOrders;

public class PricingService(Network network)
{
    private static readonly Dictionary<int, double> TermDiscounts = new()
    {
        [12] = 0, [24] = 0.05, [36] = 0.10
    };

    public decimal PricePerGbps(string a, string z) =>
        network.Routes.FirstOrDefault(route => route.Connects(a, z))?.Rate
            ?? throw new ArgumentException($"No route between {a} and {z}");

    // Volume discounts apply from 10 Gbps (10%) and from 100 Gbps (20%), inclusive.
    public decimal VolumeDiscount(int gbps) => gbps switch
    {
        > 100 => 0.20m,
        > 10 => 0.10m,
        _ => 0m
    };

    public decimal MonthlyPrice(string a, string z, int gbps, int months)
    {
        if (gbps is < 1 or > 400 || !TermDiscounts.TryGetValue(months, out var discount))
            throw new ArgumentException("Expected 1-400 Gbps and a 12, 24 or 36 month term");
        var price = PricePerGbps(a, z) * gbps * (1 - VolumeDiscount(gbps)) * (1 - (decimal)discount);
        return Math.Round(price, 2, MidpointRounding.AwayFromZero);
    }
}
