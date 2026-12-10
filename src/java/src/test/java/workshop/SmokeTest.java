package workshop;

import java.io.IOException;
import java.math.BigDecimal;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;

class SmokeTest {
    @Test
    void quotesTheReverseRouteFromTheSharedNetwork() throws IOException {
        var monthly = new PricingService(Network.load()).monthlyPrice("mrs", "pmo", 5, 12);
        assertEquals(new BigDecimal("600.00"), monthly);
    }

    @Test
    void submitsADraftOrder() throws IOException {
        var service = new OrderService(new PricingService(Network.load()));
        var order = service.create("CUST-001", "PMO", "MIL", 5, 12);
        assertEquals(OrderService.Status.DRAFT, order.status());
        assertEquals(OrderService.Status.SUBMITTED, service.transition(order.id(), OrderService.Status.SUBMITTED).status());
    }
}
