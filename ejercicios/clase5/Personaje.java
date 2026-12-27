public class Personaje {
    private String nombre;
    private int ataque;

    public Personaje(String nombre, int ataque) {
        this.nombre = nombre;
        this.ataque = ataque;
    }

    public String getNombre() {
        return nombre;
    }

    public int atacar() {
        return ataque;
    }
}
