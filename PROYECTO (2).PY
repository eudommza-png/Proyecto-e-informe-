# Sistema avanzado de Gestion de proyecto 
class Empleado:
    """Clase base para cualquier miembro del staff de la consultoría."""
    _id_contador = 500

    def __init__(self, nombre: str, tarifa_base_mensual: float):
        self._nombre = nombre  
        self._tarifa_base_mensual = tarifa_base_mensual 
        self._id_staff = Empleado._id_contador
        Empleado._id_contador += 1
        self.proyectos_activos = [] 

    def calcular_pago_mensual(self) -> float:
        """Método polimórfico. Devuelve la tarifa base."""
        return self._tarifa_base_mensual

    def obtener_limite_asignaciones(self) -> int:
        """Define el límite de asignaciones por rol."""

        if self.__class__.__name__ == "LiderEquipo":
            return 0
        return 999 

    def agregar_asignacion(self, asignacion):
        """Asigna un proyecto a la lista interna."""
        self.proyectos_activos.append(asignacion)

    def mostrar_ficha(self):
        """Muestra la información completa del miembro del staff."""
        print(f"--- Ficha de Miembro Staff ---")
        print(f"ID: {self._id_staff} | Nombre: {self._nombre} | Puesto: {self.__class__.__name__}")
        print(f"Pago Calculado: ${self.calcular_pago_mensual():.2f}")
        print(f"Asignaciones Activas: {len(self.proyectos_activos)}")



class Desarrollador(Empleado): 
    """Especialista con bono por nivel de experiencia."""
    def __init__(self, nombre, tarifa_base_mensual: float, frameworks: list, rango: str):
        super().__init__(nombre, tarifa_base_mensual)
        self._frameworks = frameworks
        self._rango = rango 

    def obtener_limite_asignaciones(self) -> int:
        """Límite de 3 asignaciones para Especialistas de Software."""
        return 3

    def calcular_pago_mensual(self) -> float:
        """Calcula el pago con incentivo por rango."""
        incentivo = 0
        if self._rango == "Junior":
            incentivo = 200
        elif self._rango == "SemiSenior":
            incentivo = 500
        elif self._rango == "Senior":
            incentivo = 1000
        return self._tarifa_base_mensual + incentivo


class Diseñador (Empleado):
    """Diseñador con bono por dominio de herramientas de diseño."""
    def __init__(self, nombre, tarifa_base_mensual: float, programas: list, area: str):
        
        super().__init__(nombre, tarifa_base_mensual)
        self._programas = programas
        self._area = area 

    def obtener_limite_asignaciones(self) -> int:
        """Límite de 2 asignaciones para Especialistas UX."""
        return 2

    def calcular_pago_mensual(self) -> float:
        """Calcula el pago con incentivos por dominio de herramientas (sin usar 'in')."""
        pago = self._tarifa_base_mensual
        incentivo = 0.0
        
        # Bono 1: 
        if len(self._programas) >= 3:
            incentivo = incentivo + 400.0 
    
        # Bono 2
        usa_figma = False
        usa_photoshop_illustrator = False
        
        for p in self._programas: 
            if p == "Figma": 
                usa_figma = True
            
            # Buscamos Photoshop 
            if p == "Photoshop" or p == "Illustrator":
                usa_photoshop_illustrator = True
        
        if usa_figma:
            incentivo = incentivo + 300.0 
        elif usa_photoshop_illustrator:
            incentivo = incentivo + 200.0

        return pago + incentivo


class Gerente (Empleado):
    """Líder que recibe un porcentaje del pago total de su equipo directo."""
    def __init__(self, nombre, tarifa_base_mensual: float, unidad: str):
        super().__init__(nombre, tarifa_base_mensual)
        self._unidad = unidad
        self._personal_directo = [] 

    def agregar_a_personal_directo(self, staff: Empleado):
        """Añade un miembro al equipo. Solo acepta EspecialistaSoftware o EspecialistaUX."""
        
        rol = staff.__class__.__name__
        

        if rol == "EspecialistaSoftware" or rol == "EspecialistaUX":
            es_duplicado = False
            for s in self._personal_directo:
                if s is staff:
                    es_duplicado = True
                    break
            
            if not es_duplicado:
                self._personal_directo.append(staff)
                print(f"{staff._nombre} añadido al personal directo de {self._nombre}.")
            else:
                print(f"Advertencia: {staff._nombre} ya es parte del personal directo de {self._nombre}.")
        else:
            print(f" Error: El Líder solo puede supervisar EspecialistaSoftware o EspecialistaUX. '{rol}' no es válido.")

    def calcular_pago_mensual(self) -> float:
        """Calcula el pago base + 15% del total de pagos del personal directo."""
        total_pagos_equipo = 0.0

        for staff in self._personal_directo:
            total_pagos_equipo = total_pagos_equipo + staff.calcular_pago_mensual()
            
        return self._tarifa_base_mensual + (total_pagos_equipo * 0.15)


class Cliente :
    """Clase de Composición: representa un proyecto de cliente."""
    def __init__(self, nombre: str, presupuesto_total: float):
        self.nombre = nombre
        self.presupuesto_total = presupuesto_total
        self.equipo_asignado = [] 

    def asignar_miembro(self, staff: Empleado):
        """Asigna un miembro si no excede su límite y no es un Líder de Equipo."""
        
        # Comprobación de duplicado
        es_duplicado = False
        for s in self.equipo_asignado:
            if s is staff:
                es_duplicado = True
                break
        if es_duplicado:
            print(f" Error: {staff._nombre} ya está en esta asignación ('{self.nombre}').")
            return
            
        # Comprobación de rol 
        if staff.__class__.__name__ == "LiderEquipo":
            print(f"Error al asignar a {staff._nombre}: Un Líder de Equipo no puede ser asignado como miembro de la asignación.")
            return

        # Comprobación de límite
        limite = staff.obtener_limite_asignaciones()
        if len(staff.proyectos_activos) >= limite:
            print(f"Error al asignar a {staff._nombre}: Alcanzó su límite de {limite} asignaciones ({staff.__class__.__name__}).")
            return
            
        # Asignación exitosa
        self.equipo_asignado.append(staff)
        staff.agregar_asignacion(self) 
        print(f"{staff._nombre} asignado a '{self.nombre}'.")

    def calculo_costo_mensual(self) -> float:
        """Devuelve la suma de los pagos mensuales del equipo asignado. (Sin usar sum())."""
        costo_acumulado = 0.0
        
        for staff in self.equipo_asignado:
            costo_acumulado = costo_acumulado + staff.calcular_pago_mensual()
        return costo_acumulado

    def verificar_rentabilidad(self) -> bool:
        """Retorna True si el costo mensual es <= 70% del presupuesto total."""
        costo = self.calculo_costo_mensual()
        limite_rentabilidad = self.presupuesto_total * 0.7
        es_rentable = costo <= limite_rentabilidad
        
        print(f"\n--- Rentabilidad de Asignación '{self.nombre}' ---")
        print(f"Presupuesto Total: ${self.presupuesto_total:,.2f}")
        print(f"Costo Mensual Acumulado: ${costo:,.2f}")
        print(f"Umbral de Rentabilidad (70%): ${limite_rentabilidad:,.2f}")
        print(f"Rentable: {'SÍ' if es_rentable else ' NO'}")
        
        return es_rentable

def generar_reporte_staff(lista_staff: list):
    """Procesa una lista de miembros y muestra su ficha completa."""
    print("\n" + "="*50)
    print("REPORTE DE PERSONAL Y ASIGNACIONES")
    print("="*50)
    
    for staff in lista_staff:
        staff.mostrar_ficha()
        print("-" * 30)

#  PRUEBA 
if __name__ == "__main__":
    print(" INICIO DEL SISTEMA DE CONSULTORÍA ")
    
    print("\n1. CREACIÓN DE PERSONAL :")
    
    soft_senior = Desarrollador("Daniela", 3000, ["React", "Python"], "Senior") 
    
    soft_junior = Desarrollador("Andrés", 1500, ["Go", "SQL"], "Junior") 
    
    ux_pro = Diseñador ("Sofía", 2000, ["Figma", "Illustrator", "InDesign", "Sketch"], "UI/UX")
    lider_it = Gerente("Ricardo", 5000, "Desarrollo Cloud")

    print("\n2. CONFIGURACIÓN DE EQUIPO Y PAGO DEL LIDER:")
    lider_it.agregar_a_personal_directo(soft_senior)
    lider_it.agregar_a_personal_directo(soft_junior)
    lider_it.agregar_a_personal_directo(ux_pro)
    lider_it.agregar_a_personal_directo(lider_it) #


    a1 = Cliente ("Plataforma SaaS", 20000.00)
    a2 = Cliente("MVP App Móvil", 5000.00)
    a3 = Cliente("Diseño de Landing", 1000.00)
    a4 = Cliente("Soporte General", 500.00)

    print("\n3. ASIGNACIÓN DE PROYECTOS:")
    
    
    a1.asignar_miembro(soft_senior) 
    a2.asignar_miembro(soft_senior) 
    a3.asignar_miembro(soft_senior) 
    a4.asignar_miembro(soft_senior) 

    a1.asignar_miembro(soft_junior) 

    
    a2.asignar_miembro(ux_pro) 
    a3.asignar_miembro(ux_pro) 
    a4.asignar_miembro(ux_pro) 

    a1.asignar_miembro(lider_it) 

    #Reporte Final
    lista_staff_completa = [soft_senior, soft_junior, ux_pro, lider_it]
    generar_reporte_staff(lista_staff_completa)
    
    # Verificación de Rentabilidad
    a1.verificar_rentabilidad() 
    a2.verificar_rentabilidad() 
    a3.verificar_rentabilidad()
    a4.verificar_rentabilidad() 

    print("\n FIN DEL SISTEMA DE CONSULTORÍA ")