package vista;

import java.util.Scanner;

import controlador.ControladorMarcador;
import controlador.Equipo;

public class MarcadorTerminal implements MarcadorInterfaz {
    private Scanner entrada;

    public MarcadorTerminal() {
        entrada = new Scanner(System.in);
    }

    @Override
    public void iniciar(ControladorMarcador controlador) {
        int opcion;
        do {
            System.out.println("1. Gol local  2. Gol visitante  0. Salir");
            opcion = entrada.nextInt();
            if (opcion == 1) {
                controlador.setEquipo(Equipo.LOCAL);
                controlador.actionPerformed(null);
            } else if (opcion == 2) {
                controlador.setEquipo(Equipo.VISITANTE);
                controlador.actionPerformed(null);
            }
        } while (opcion != 0);
    }

    @Override
    public void mostrarMarcador(int golesLocal, int golesVisitante) {
        System.out.println("Local " + golesLocal + " - " + golesVisitante + " Visitante");
    }
}
