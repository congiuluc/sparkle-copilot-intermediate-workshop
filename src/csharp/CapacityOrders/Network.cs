using System.Text.Json;
using System.Text.Json.Serialization;

namespace CapacityOrders;

public record Customer(string Id, bool Active, [property: JsonPropertyName("credit_limit_eur")] decimal CreditLimit);
public record Route(
    [property: JsonPropertyName("a_end")] string AEnd,
    [property: JsonPropertyName("z_end")] string ZEnd,
    [property: JsonPropertyName("price_per_gbps_month_eur")] decimal Rate)
{
    public bool Connects(string a, string z) =>
        (AEnd.Equals(a, StringComparison.OrdinalIgnoreCase) && ZEnd.Equals(z, StringComparison.OrdinalIgnoreCase)) ||
        (AEnd.Equals(z, StringComparison.OrdinalIgnoreCase) && ZEnd.Equals(a, StringComparison.OrdinalIgnoreCase));
}

public record Network(Route[] Routes, Customer[] Customers)
{
    public static Network Load()
    {
        using var stream = File.OpenRead(Path.Combine(AppContext.BaseDirectory, "network.json"));
        return JsonSerializer.Deserialize<Network>(stream, new JsonSerializerOptions(JsonSerializerDefaults.Web))
            ?? throw new InvalidDataException("Expected a network object in network.json");
    }
}
