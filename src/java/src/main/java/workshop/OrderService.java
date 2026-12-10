package workshop;

import java.math.BigDecimal;
import java.util.HashMap;
import java.util.Map;
import java.util.Set;

public class OrderService {
    public enum Status { DRAFT, SUBMITTED, APPROVED, PROVISIONING, ACTIVE, CANCELLED }

    // ACTIVE orders require a separate disconnection process.
    static final Map<Status, Set<Status>> ALLOWED_TRANSITIONS = Map.of(
        Status.DRAFT, Set.of(Status.SUBMITTED, Status.CANCELLED),
        Status.SUBMITTED, Set.of(Status.APPROVED, Status.CANCELLED),
        Status.APPROVED, Set.of(Status.PROVISIONING, Status.CANCELLED),
        Status.PROVISIONING, Set.of(Status.ACTIVE, Status.CANCELLED),
        Status.ACTIVE, Set.of(), Status.CANCELLED, Set.of());

    public record Order(int id, Network.Customer customer, String aEnd, String zEnd, int gbps,
                        int months, BigDecimal monthlyPrice, Status status) {}

    private final Map<Integer, Order> orders = new HashMap<>();
    private final PricingService pricing;

    public OrderService(PricingService pricing) {
        this.pricing = pricing;
    }

    public Order create(String customerId, String a, String z, int gbps, int months) {
        var customer = pricing.network().customers().stream().filter(c -> c.id().equals(customerId)).findFirst()
            .orElseThrow(() -> new IllegalArgumentException("Unknown customer: " + customerId));
        if (!customer.active()) throw new IllegalArgumentException("Inactive customer: " + customerId);
        var order = new Order(orders.size() + 1, customer, a, z, gbps, months,
                              pricing.monthlyPrice(a, z, gbps, months), Status.DRAFT);
        orders.put(order.id(), order);
        return order;
    }

    public Order transition(int id, Status target) {
        var order = orders.get(id);
        if (order == null) throw new IllegalArgumentException("Unknown order: " + id);
        if (target == Status.CANCELLED ? order.status() == Status.CANCELLED
                                      : !ALLOWED_TRANSITIONS.get(order.status()).contains(target)) {
            throw new IllegalStateException("Cannot move from " + order.status() + " to " + target);
        }
        if (target == Status.APPROVED && order.monthlyPrice().compareTo(order.customer().creditLimit()) > 0) {
            throw new IllegalStateException("Monthly price exceeds customer credit limit");
        }
        var updated = new Order(id, order.customer(), order.aEnd(), order.zEnd(), order.gbps(),
                                order.months(), order.monthlyPrice(), target);
        orders.put(id, updated);
        return updated;
    }
}
