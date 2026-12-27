public class App {
    public static void main(String[] args) {
        Jugador ana = new Jugador("Ana");
        Jugador luis = new Jugador("Luis");

        ana.sumarPuntos(50);
        ana.sumarPuntos(-20);
        ana.perderVida();

        luis.perderVida();
        luis.perderVida();
        luis.perderVida();
        luis.perderVida();

        System.out.println(ana.getNombre() + ": " + ana.getPuntos() + " puntos, " + ana.getVidas() + " vidas");
        System.out.println(luis.getNombre() + ": " + luis.getPuntos() + " puntos, " + luis.getVidas() + " vidas");
        System.out.println("Ana sigue en juego: " + ana.sigueEnJuego());
        System.out.println("Luis sigue en juego: " + luis.sigueEnJuego());
    }
}
