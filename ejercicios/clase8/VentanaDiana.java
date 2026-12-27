import java.awt.Graphics;

import javax.swing.JFrame;

// Por completar: implemente MouseListener.
public class VentanaDiana extends JFrame {
    public VentanaDiana() {
        // Por completar: registre la escucha del ratón.

        setSize(400, 400);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setVisible(true);
    }

    @Override
    public void paint(Graphics g) {
        super.paint(g);
        // Por completar: dibuje la diana.
    }
}
