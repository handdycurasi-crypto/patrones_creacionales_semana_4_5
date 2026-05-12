#include <iostream>
using namespace std;

class Configuracion {
private:
    static Configuracion* instancia;
    string nombre;

    Configuracion() {
        nombre = "Sistema POO2";
    }

    Configuracion(const Configuracion&) = delete;
    Configuracion& operator=(const Configuracion&) = delete;

public:
    static Configuracion* obtenerInstancia() {
        if (instancia == nullptr) {
            instancia = new Configuracion();
        }

        return instancia;
    }

    void mostrarMensaje() {
        cout << "Configuracion global cargada." << endl;
        cout << "Nombre del sistema: " << nombre << endl;
    }

    static void liberarInstancia() {
        delete instancia;
        instancia = nullptr;
    }
};

Configuracion* Configuracion::instancia = nullptr;

int main() {
    Configuracion* config1 = Configuracion::obtenerInstancia();
    Configuracion* config2 = Configuracion::obtenerInstancia();

    config1->mostrarMensaje();

    cout << "Direccion de config1: " << config1 << endl;
    cout << "Direccion de config2: " << config2 << endl;

    if (config1 == config2) {
        cout << "Se creo una unica instancia." << endl;
    } else {
        cout << "Se crearon instancias diferentes." << endl;
    }

    Configuracion::liberarInstancia();

    return 0;
}
