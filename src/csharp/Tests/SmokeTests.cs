using Xunit;

namespace CapacityOrders.Tests;

public class SmokeTests
{
    [Fact]
    public void QuotesTheReverseRouteFromTheSharedNetwork()
    {
        var pricing = new PricingService(Network.Load());
        Assert.Equal(600.00m, pricing.MonthlyPrice("mrs", "pmo", 5, 12));
    }

    [Fact]
    public void SubmitsADraftOrder()
    {
        var service = new OrderService(Network.Load());
        var order = service.Create("CUST-001", "PMO", "MIL", 5, 12);
        Assert.Equal(Status.Draft, order.Status);
        Assert.Equal(Status.Submitted, service.Transition(order.Id, Status.Submitted).Status);
    }
}
