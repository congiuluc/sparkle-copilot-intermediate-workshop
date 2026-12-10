package workshop;

import java.io.IOException;
import java.math.BigDecimal;

public class App {
    public static void main(String[] args) throws IOException {
        if (args.length == 1 && args[0].equals("billing-demo")) {
            System.out.println(LegacyBilling.calc2(10, 95, "IT", 12, false, false));
            return;
        }
        if (args.length != 5 || !args[0].equals("quote")) {
            throw new IllegalArgumentException("Usage: quote A_END Z_END GBPS MONTHS | billing-demo");
        }
        int months = Integer.parseInt(args[4]);
        var monthly = new PricingService(Network.load()).monthlyPrice(args[1], args[2], Integer.parseInt(args[3]), months);
        System.out.println("Monthly price: " + monthly + " EUR");
        System.out.println("Contract total: " + monthly.multiply(BigDecimal.valueOf(months)) + " EUR");
    }
}
