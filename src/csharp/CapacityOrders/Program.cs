using CapacityOrders;
using System.Globalization;

CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
if (args is ["billing-demo"])
{
    Console.WriteLine(LegacyBilling.Calc2(10, 95, "IT", 12, false, false));
    return 0;
}
if (args is not ["quote", var a, var z, var bandwidth, var term]
    || !int.TryParse(bandwidth, out var gbps) || !int.TryParse(term, out var months))
{
    Console.Error.WriteLine("Usage: quote A_END Z_END GBPS MONTHS | billing-demo");
    return 1;
}
var monthly = new PricingService(Network.Load()).MonthlyPrice(a, z, gbps, months);
Console.WriteLine($"Monthly price: {monthly:F2} EUR");
Console.WriteLine($"Contract total: {monthly * months:F2} EUR");
return 0;
