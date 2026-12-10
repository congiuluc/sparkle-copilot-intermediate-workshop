namespace CapacityOrders;

public enum Status { Draft, Submitted, Approved, Provisioning, Active, Cancelled }

public record Order(int Id, Customer Customer, string AEnd, string ZEnd, int Gbps,
                    int Months, decimal MonthlyPrice, Status Status);

public class OrderService(Network network)
{
    // Active orders require a separate disconnection process.
    private static readonly Dictionary<Status, Status[]> AllowedTransitions = new()
    {
        [Status.Draft] = [Status.Submitted, Status.Cancelled],
        [Status.Submitted] = [Status.Approved, Status.Cancelled],
        [Status.Approved] = [Status.Provisioning, Status.Cancelled],
        [Status.Provisioning] = [Status.Active, Status.Cancelled],
        [Status.Active] = [], [Status.Cancelled] = []
    };

    private readonly Dictionary<int, Order> orders = new();
    private readonly PricingService pricing = new(network);

    public Order Create(string customerId, string a, string z, int gbps, int months)
    {
        var customer = network.Customers.FirstOrDefault(c => c.Id == customerId)
            ?? throw new ArgumentException($"Unknown customer: {customerId}");
        if (!customer.Active) throw new InvalidOperationException($"Inactive customer: {customerId}");
        var order = new Order(orders.Count + 1, customer, a, z, gbps, months,
                              pricing.MonthlyPrice(a, z, gbps, months), Status.Draft);
        orders.Add(order.Id, order);
        return order;
    }

    public Order Transition(int id, Status target)
    {
        if (!orders.TryGetValue(id, out var order)) throw new ArgumentException($"Unknown order: {id}");
        if (target == Status.Cancelled ? order.Status == Status.Cancelled : !AllowedTransitions[order.Status].Contains(target))
            throw new InvalidOperationException($"Cannot move from {order.Status} to {target}");
        if (target == Status.Approved && order.MonthlyPrice > order.Customer.CreditLimit)
            throw new InvalidOperationException("Monthly price exceeds customer credit limit");
        return orders[id] = order with { Status = target };
    }
}
