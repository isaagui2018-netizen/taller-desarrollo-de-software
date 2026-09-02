from abc import ABC, abstractmethod

class Cliente:

    def __init__(self, id_cliente, nombre):
        self.__id_cliente = id_cliente
        self.__nombre = nombre
        self.__cuentas = []
        self.__facturas = []
        self.__pagos = []

    # Getters
    def get_id_cliente(self):
        return self.__id_cliente

    def get_nombre(self):
        return self.__nombre

    def get_cuentas(self):
        return self.__cuentas

    def get_facturas(self):
        return self.__facturas

    def get_pagos(self):
        return self.__pagos

    def agregar_cuenta(self, cuenta):
        self.__cuentas.append(cuenta)

    def agregar_factura(self, factura):
        self.__facturas.append(factura)

    def agregar_pago(self, pago):
        self.__pagos.append(pago)

    def obtener_pagos(self):

        print("\n--- PAGOS DEL CLIENTE ---")

        if len(self.__pagos) == 0:
            print("No hay pagos registrados.")
        else:
            for pago in self.__pagos:
                print(pago)

    def obtener_facturas(self):

        print("\n--- FACTURAS DEL CLIENTE ---")

        if len(self.__facturas) == 0:
            print("No hay facturas registradas.")
        else:
            for factura in self.__facturas:
                print(factura)



class Cuenta(ABC):

    def __init__(self, numero_cuenta, saldo_inicial):
        self.__numero_cuenta = numero_cuenta
        self.__saldo = saldo_inicial


    def get_numero_cuenta(self):
        return self.__numero_cuenta

    def get_saldo(self):
        return self.__saldo

    def depositar(self, monto):

        if monto > 0:
            self.__saldo += monto
            print("Depósito realizado correctamente.")
        else:
            print("El monto debe ser mayor a cero.")

    def retirar(self, monto):

        if monto <= 0:
            print("El monto debe ser mayor a cero.")
            return False

        if self.__saldo >= monto:
            self.__saldo -= monto
            return True
        else:
            return False

  
    @abstractmethod
    def get_tipo_cuenta(self):
        pass

    def mostrar_informacion(self):

        print("Número de cuenta:", self.__numero_cuenta)
        print("Tipo de cuenta:", self.get_tipo_cuenta())
        print("Saldo:", self.__saldo)


class CuentaAhorros(Cuenta):

    def get_tipo_cuenta(self):
        return "Cuenta de Ahorros"



class CuentaCorriente(Cuenta):

    def get_tipo_cuenta(self):
        return "Cuenta Corriente"




class Factura:

    def __init__(self, id_factura, servicio, valor):
        self.__id_factura = id_factura
        self.__servicio = servicio
        self.__valor = valor
        self.__pagada = False

    def get_id_factura(self):
        return self.__id_factura

    def get_servicio(self):
        return self.__servicio

    def get_valor(self):
        return self.__valor

    def esta_pagada(self):
        return self.__pagada

    def marcar_pagada(self):
        self.__pagada = True

    def __str__(self):

        if self.__pagada:
            estado = "PAGADA"
        else:
            estado = "PENDIENTE"

        return (
            f"Factura ID: {self.__id_factura} | "
            f"Servicio: {self.__servicio} | "
            f"Valor: ${self.__valor} | "
            f"Estado: {estado}"
        )



class Pago:

    def __init__(self, id_pago, factura, cuenta, monto):
        self.__id_pago = id_pago
        self.__factura = factura
        self.__cuenta = cuenta
        self.__monto = monto

    def get_id_pago(self):
        return self.__id_pago

    def get_monto(self):
        return self.__monto

    def __str__(self):

        return (
            f"Pago ID: {self.__id_pago} | "
            f"Servicio: {self.__factura.get_servicio()} | "
            f"Monto: ${self.__monto} | "
            f"Cuenta: {self.__cuenta.get_numero_cuenta()}"
        )




def procesar_pago(cliente, factura, cuenta):

    print("\n--- PROCESANDO PAGO ---")

    
    if factura.esta_pagada():

        print("La factura ya se encuentra pagada.")
        return

    monto = factura.get_valor()

    
    if cuenta.retirar(monto):

        
        factura.marcar_pagada()

        
        nuevo_pago = Pago(
            len(cliente.get_pagos()) + 1,
            factura,
            cuenta,
            monto
        )

        
        cliente.agregar_pago(nuevo_pago)

        print("Pago realizado correctamente.")

    else:

        print("Saldo insuficiente.")
        print("No fue posible realizar el pago.")




def main():

    print("========================================")
    print(" SISTEMA DE PAGOS DE SERVICIOS PUBLICOS ")
    print("========================================")

    
    cliente = Cliente(
        1,
        "Isabela Aguirre"
    )

    

    cuenta_ahorros = CuentaAhorros(
        "001",
        500000
    )

    cuenta_corriente = CuentaCorriente(
        "002",
        300000
    )

    cliente.agregar_cuenta(cuenta_ahorros)
    cliente.agregar_cuenta(cuenta_corriente)



    factura_agua = Factura(
        1,
        "Servicio de Agua",
        50000
    )

    factura_energia = Factura(
        2,
        "Servicio de Energia",
        80000
    )

    cliente.agregar_factura(factura_agua)
    cliente.agregar_factura(factura_energia)



    print("\n--- CUENTAS DEL CLIENTE ---")

    for cuenta in cliente.get_cuentas():
        cuenta.mostrar_informacion()
        print()



    print("\n--- CONSULTAR SALDO ---")

    print(
        "Saldo de la cuenta de ahorros: $",
        cuenta_ahorros.get_saldo()
    )



    cliente.obtener_facturas()


    procesar_pago(
        cliente,
        factura_agua,
        cuenta_ahorros
    )


    print("\n--- SALDO DESPUES DEL PAGO ---")

    print(
        "Saldo actual: $",
        cuenta_ahorros.get_saldo()
    )


    cliente.obtener_pagos()


    cliente.obtener_facturas()

    print("\n========================================")
    print(" FIN DEL PROGRAMA ")
    print("========================================")


if __name__ == "__main__":
    main()