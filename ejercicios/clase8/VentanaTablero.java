import java.awt.Container;

import javax.swing.JFrame;

public class VentanaTablero extends JFrame {
    private Container contenedor;

    public VentanaTablero() {
        contenedor = getContentPane();

        // Por completar: arme el tablero con BorderLayout, un JPanel y GridLayout.

        setSize(300, 350);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setVisible(true);
    }
}
