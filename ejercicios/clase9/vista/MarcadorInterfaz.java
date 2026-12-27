package vista;

import controlador.ControladorMarcador;

public interface MarcadorInterfaz {
    public void iniciar(ControladorMarcador controlador);

    public void mostrarMarcador(int golesLocal, int golesVisitante);
}
