import java.awt.Container;
import java.awt.FlowLayout;

import javax.swing.JButton;
import javax.swing.JCheckBox;
import javax.swing.JComboBox;
import javax.swing.JFrame;
import javax.swing.JLabel;

// Por completar: implemente ActionListener e ItemListener.
public class VentanaPersonaje extends JFrame {
    private Container contenedor;
    private JComboBox<String> clases;
    private JCheckBox escudo;
    private JCheckBox capa;
    private JButton crear;

    public VentanaPersonaje() {
        contenedor = getContentPane();
        contenedor.setLayout(new FlowLayout());

        String[] opciones = { "Guerrero", "Mago" };
        clases = new JComboBox<String>(opciones);
        escudo = new JCheckBox("Escudo");
        capa = new JCheckBox("Capa");
        crear = new JButton("Crear");

        contenedor.add(new JLabel("Clase"));
        contenedor.add(clases);
        contenedor.add(escudo);
        contenedor.add(capa);
        contenedor.add(crear);

        // Por completar: registre las escuchas de cada componente.

        setSize(400, 150);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setVisible(true);
    }
}
