from ejecicio import persona 

juan = persona("juan", "castellans", 15)
juan.mostrarpersonas()


leidy = personas("leydy", "alvarez", 18)
leidy.mostrarpersona()

leidy.apellidos = "perez"
leidy.mostrarpersona()

juan = leidy 

juan.mostrarpersona()