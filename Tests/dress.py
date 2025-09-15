import pygame
import tkinter as tk

# Initialize Tkinter
hidden_root = tk.Tk()
hidden_root.withdraw()  # Hide the main root window

def open_tkinter_window():
    win = tk.Toplevel(hidden_root)
    win.title("Tkinter Popup")
    tk.Label(win, text="This is a Tkinter window").pack(padx=20, pady=20)
    win.lift()  # Bring the window to the front
    win.focus_force()

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Pygame + Tkinter")

# Define a simple button
button_rect = pygame.Rect(150, 120, 100, 50)
font = pygame.font.SysFont(None, 24)


# Runs the code 
running = True
while running:
    
    #Background
    screen.fill((30, 30, 30))

    # Draw button
    pygame.draw.rect(screen, (0, 200, 0), button_rect)
    text_surface = font.render("Open Window", True, (255, 255, 255))
    screen.blit(text_surface, (button_rect.x + 10, button_rect.y + 15))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if button_rect.collidepoint(event.pos):
                open_tkinter_window()

    pygame.display.flip()

pygame.quit()