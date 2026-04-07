import pygame, math, random
pygame.init()

Width, Height = 1200, 800

Screen = pygame.display.set_mode([Width, Height])
pygame.display.set_caption("The circles' consumption")

Font = pygame.font.Font(None, 36)

Puntuacion = 0

Running = True
Game_Over = False

Jugador_X, Jugador_Y = Width // 2, Height // 2
Jugador_Radio = 20
Jugador_Velocidad = 1
Jugador_Vidas = 1

Enemigo_X, Enemigo_Y = Width // 2, 5
Enemigo_Radio = 5
Enemigo_Velocidad = 0.2
Enemigo_Colision = False

Objetos = []

Tiempo_Inicio = pygame.time.get_ticks()
Tiempo_Enemigo = pygame.time.get_ticks()
Tiempo_Objeto = pygame.time.get_ticks()
Intervalo = random.randint(1750, 7000)


Disminuir_Enemigo = 20

def Crear_Boton(Boton_Texto, Boton_X, Boton_Y, Boton_W, Boton_H, Boton_Color):

    pygame.draw.rect(Screen, Boton_Color, (Boton_X, Boton_Y, Boton_W, Boton_H))
    Texto_Boton = Font.render(Boton_Texto, True, (255, 255, 255))
    Centrar_Texto = Texto_Boton.get_rect(center=(Boton_X + Boton_W // 2, Boton_Y + Boton_H // 2))
    Screen.blit(Texto_Boton, Centrar_Texto)

    return pygame.Rect(Boton_X, Boton_Y, Boton_W, Boton_H)

def Reinicio_Juego():
    global Jugador_X, Jugador_Y, Jugador_Vidas, Enemigo_X, Enemigo_Y, Enemigo_Radio, Puntuacion, Tiempo_Inicio, Game_Over

    Jugador_X, Jugador_Y = Width // 2, Height // 2
    Jugador_Vidas = 1

    Enemigo_X, Enemigo_Y = Width // 2, 5
    Enemigo_Radio = 5

    Objetos.clear()

    Puntuacion = 0

    Tiempo_Inicio = pygame.time.get_ticks()

    Game_Over = False

while Running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Running = False
        if event.type == pygame.MOUSEBUTTONDOWN and Game_Over:
            Mouse_Posicion = pygame.mouse.get_pos()
            if Boton_Reintentar.collidepoint(Mouse_Posicion):
                print("Reiniciando el juego...")
                Reinicio_Juego()

    Tiempo_Actual = pygame.time.get_ticks()
    Tiempo_Total = (Tiempo_Actual - Tiempo_Inicio) // 1000

    Minutos = Tiempo_Total // 60
    Segundos = Tiempo_Total % 60

    Mostrar_Tiempo = f"{Minutos:02}:{Segundos:02}"

    Teclas = pygame.key.get_pressed()
    if Teclas[pygame.K_a] or Teclas[pygame.K_LEFT]:
        Jugador_X -= Jugador_Velocidad
    if Teclas[pygame.K_d] or Teclas[pygame.K_RIGHT]:
        Jugador_X += Jugador_Velocidad
    if Teclas[pygame.K_w] or Teclas[pygame.K_UP]:
        Jugador_Y -= Jugador_Velocidad
    if Teclas[pygame.K_s] or Teclas[pygame.K_DOWN]:
        Jugador_Y += Jugador_Velocidad

    if Teclas[pygame.K_h]:
        Mouse_X, Mouse_Y = pygame.mouse.get_pos()
        Jugador_X = Mouse_X
        Jugador_Y = Mouse_Y

    if Jugador_X - Jugador_Radio < 0:
        Jugador_X = Jugador_Radio
    if Jugador_X + Jugador_Radio > Width:
        Jugador_X = Width - Jugador_Radio
    if Jugador_Y - Jugador_Radio < 0:
        Jugador_Y = Jugador_Radio
    if Jugador_Y + Jugador_Radio > Height:
        Jugador_Y = Height - Jugador_Radio

    if not Game_Over:
        Screen.fill((255, 255, 255))

        pygame.draw.circle(Screen, (0, 0, 255), (Jugador_X, Jugador_Y), Jugador_Radio)
        pygame.draw.circle(Screen, (255, 0, 0), (Enemigo_X, Enemigo_Y), Enemigo_Radio)

        Texto_Puntuacion = Font.render(f"Puntuacion: {Puntuacion}", True, (165, 145, 0))
        Texto_Tiempo = Font.render(Mostrar_Tiempo, True, (0, 0, 0))
    
        Screen.blit(Texto_Puntuacion, (Width - Texto_Puntuacion.get_width() - 50, 50))
        Screen.blit(Texto_Tiempo, (50, 50))

        Diferencia_X = Jugador_X - Enemigo_X
        Diferencia_Y = Jugador_Y - Enemigo_Y   

        Distancia = math.sqrt((Diferencia_X)** 2 + (Diferencia_Y)** 2)
        if Distancia < Jugador_Radio + Enemigo_Radio:
            if not Enemigo_Colision: 
                print("Colisión con enemigo")
                Jugador_Vidas -= 1
                Enemigo_Colision = True
        else:
            Enemigo_Colision = False

        if Distancia != 0:
            Enemigo_X += (Diferencia_X / Distancia) * Enemigo_Velocidad
            Enemigo_Y += (Diferencia_Y / Distancia) * Enemigo_Velocidad
        
        if Tiempo_Actual - Tiempo_Enemigo >= 100:
            Enemigo_Radio += 1    
            Tiempo_Enemigo = Tiempo_Actual

        if Tiempo_Actual - Tiempo_Objeto >= Intervalo:   #Creación de objetos
            Objeto_X = random.randint(0, Width)
            Objeto_Y = random.randint(0, Height)
            Objeto_Radio = random.randint(15, 30)
            Tiempo_Objeto = Tiempo_Actual

            Objetos.append({"X": Objeto_X, "Y": Objeto_Y, "Radio": Objeto_Radio, "Colisión": False})

        for C in Objetos:

            pygame.draw.circle(Screen, (0, 255, 0), (C["X"], C["Y"],), C["Radio"])

            Objeto_Dif_X = C["X"]
            Objeto_Dif_Y = C["Y"]

            Diferencia_Objeto_X = Jugador_X - Objeto_Dif_X
            Diferencia_Objeto_Y = Jugador_Y - Objeto_Dif_Y

            Distancia_Objeto = math.sqrt((Diferencia_Objeto_X)**2 + (Diferencia_Objeto_Y)**2)
            if Distancia_Objeto < Jugador_Radio + C["Radio"]:
                if not C["Colisión"]:
                    print("Colisión con objeto")
                    Enemigo_Radio  -= Disminuir_Enemigo
                    C["Colisión"] = True
                    Puntuacion += 5
                    Objetos.remove(C)
            else:
                C["Colisión"] = False

        if Jugador_Vidas == 0:
            Game_Over = True

    else:
        Screen.fill((0, 0, 0))
        Texto_GameOver = Font.render("GAME OVER", True, (255, 0, 0)) 
        
        
        Boton_Reintentar = Crear_Boton("Reintentar", Width // 2 - 100, Height // 2, 200, 100, (0, 0, 0))
        Screen.blit(Texto_GameOver, (Width // 2 - 75, Height // 2 - 50))
    pygame.display.flip()

pygame.quit()