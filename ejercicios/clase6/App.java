import java.util.ArrayList;

public class App {
    public static void main(String[] args) {
        ArrayList<Personaje> equipo = new ArrayList<Personaje>();
        ArrayList<Curable> heridos = new ArrayList<Curable>();

        // Por completar: cree los objetos y agréguelos a las listas.

        int total = 0;
        for (int i = 0; i < equipo.size(); i++) {
            int ataque = equipo.get(i).atacar();
            System.out.println(equipo.get(i).getNombre() + " ataca con " + ataque);
            total = total + ataque;
        }
        System.out.println("Ataque del equipo: " + total);

        for (int i = 0; i < heridos.size(); i++) {
            heridos.get(i).curar(5);
            System.out.println("Vida: " + heridos.get(i).getVida());
        }
    }
}
