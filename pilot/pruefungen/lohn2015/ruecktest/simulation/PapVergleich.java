import de.powerproject.lohnpap.pap.*;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;

/** Liest je Zeile ID, Jahr, Monat, Lohn in Cent, Klasse und Kind (0/1). */
public class PapVergleich {
    public static void main(String[] args) throws Exception {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String zeile;
        while ((zeile = in.readLine()) != null) {
            String[] z = zeile.split(" ");
            int jahr = Integer.parseInt(z[1]), monat = Integer.parseInt(z[2]);
            int klasse = Integer.parseInt(z[4]);
            boolean kind = z[5].equals("1");
            LohnsteuerInterface pap;
            if (jahr == 2016) pap = new Lohnsteuer2016();
            else if (jahr == 2015 && monat == 12) pap = new Lohnsteuer2015Dezember();
            else if (jahr == 2015) pap = new Lohnsteuer2015();
            else throw new IllegalArgumentException("Unbekannter Rechtsstand");
            pap.setAf(0);
            pap.setLzz(2);
            pap.setRe4(new BigDecimal(z[3]));
            pap.setStkl(klasse);
            pap.setKvz(new BigDecimal(jahr == 2015 ? "0.9" : "1.1"));
            pap.setPvz(kind ? 0 : 1);
            pap.setZkf(!kind || klasse == 6 ? BigDecimal.ZERO :
                klasse == 4 ? BigDecimal.ONE : new BigDecimal("0.5"));
            pap.main();
            System.out.println(z[0] + " " + pap.getLstlzz().intValueExact()
                + " " + pap.getSolzlzz().intValueExact());
        }
    }
}
