public class Persona {
    String nombres;
    String apellidos;
    int edad;

    public Persona(String nombres, String apellidos, int edad) {
        this.nombres = nombres;
        this.apellidos = apellidos;
        this.edad = edad;
    }

    public void mostrarDatos() {
        System.out.println("Nombres: " + nombres);
        System.out.println("Apellidos: " + apellidos);
        System.out.println("Edad: " + edad);
    }

    public static void main(String[] args) {
        Persona p1 = new Persona("Ana", "Torres", 19);
        p1.mostrarDatos();
    }
}