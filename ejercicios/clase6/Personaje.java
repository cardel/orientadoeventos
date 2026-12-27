public class Personaje {
    private String nombre;

    public Personaje(String nombre) {
        this.nombre = nombre;
    }

    public String getNombre() {
        return nombre;
    }

    // Por completar: convierta la clase y este método en abstractos.
    public int atacar() {
        return 0;
    }
}
