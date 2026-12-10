package workshop;

import com.google.gson.Gson;
import com.google.gson.annotations.SerializedName;
import java.io.IOException;
import java.io.InputStreamReader;
import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Objects;

public record Network(List<Route> routes, List<Customer> customers) {
    public record Route(@SerializedName("a_end") String aEnd, @SerializedName("z_end") String zEnd,
                        @SerializedName("price_per_gbps_month_eur") BigDecimal rate) {
        boolean connects(String a, String z) {
            return (aEnd.equalsIgnoreCase(a) && zEnd.equalsIgnoreCase(z))
                || (aEnd.equalsIgnoreCase(z) && zEnd.equalsIgnoreCase(a));
        }
    }

    public record Customer(String id, boolean active, @SerializedName("credit_limit_eur") BigDecimal creditLimit) {}

    public static Network load() throws IOException {
        var stream = Objects.requireNonNull(Network.class.getResourceAsStream("/network.json"), "Missing network.json");
        try (var reader = new InputStreamReader(stream, StandardCharsets.UTF_8)) {
            return new Gson().fromJson(reader, Network.class);
        }
    }
}
