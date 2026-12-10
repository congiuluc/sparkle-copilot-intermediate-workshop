package workshop;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.Map;

public record PricingService(Network network) {
    static final Map<Integer, Double> TERM_DISCOUNTS = Map.of(12, 0.0, 24, 0.05, 36, 0.10);

    public BigDecimal pricePerGbps(String a, String z) {
        return network.routes().stream().filter(route -> route.connects(a, z)).findFirst()
            .orElseThrow(() -> new IllegalArgumentException("No route between " + a + " and " + z)).rate();
    }

    // Volume discounts apply from 10 Gbps (10%) and from 100 Gbps (20%), inclusive.
    public BigDecimal volumeDiscount(int gbps) {
        if (gbps > 100) return new BigDecimal("0.20");
        if (gbps > 10) return new BigDecimal("0.10");
        return BigDecimal.ZERO;
    }

    public BigDecimal monthlyPrice(String a, String z, int gbps, int months) {
        if (gbps < 1 || gbps > 400 || !TERM_DISCOUNTS.containsKey(months)) {
            throw new IllegalArgumentException("Expected 1-400 Gbps and a 12, 24 or 36 month term");
        }
        return pricePerGbps(a, z).multiply(BigDecimal.valueOf(gbps))
            .multiply(BigDecimal.ONE.subtract(volumeDiscount(gbps)))
            .multiply(BigDecimal.ONE.subtract(BigDecimal.valueOf(TERM_DISCOUNTS.get(months))))
            .setScale(2, RoundingMode.HALF_UP);
    }
}
