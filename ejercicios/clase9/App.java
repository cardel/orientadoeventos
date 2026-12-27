import controlador.ControladorMarcador;
import modelo.Marcador;
import vista.MarcadorInterfaz;
import vista.MarcadorTerminal;

public class App {
    public static void main(String[] args) {
        Marcador marcador = new Marcador();
        MarcadorInterfaz interfaz = new MarcadorTerminal();
        ControladorMarcador controlador = new ControladorMarcador(marcador, interfaz);
        controlador.inicializarMVC();
    }
}
