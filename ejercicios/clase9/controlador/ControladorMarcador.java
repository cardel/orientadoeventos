package controlador;

import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

import modelo.Marcador;
import vista.MarcadorInterfaz;

public class ControladorMarcador implements ActionListener {
    private Marcador marcador;
    private MarcadorInterfaz interfaz;
    private Equipo equipo;

    public ControladorMarcador(Marcador marcador, MarcadorInterfaz interfaz) {
        this.marcador = marcador;
        this.interfaz = interfaz;
    }

    public void setEquipo(Equipo equipo) {
        this.equipo = equipo;
    }

    public void inicializarMVC() {
        interfaz.iniciar(this);
    }

    @Override
    public void actionPerformed(ActionEvent e) {
        // Por completar: pida al modelo que anote el gol del equipo
        // y a la interfaz que muestre el marcador.
    }
}
