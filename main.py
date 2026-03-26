import pygame
from menu import Menu
from game import Game

if __name__ == '__main__':
    pygame.init()
    
    # Show menu
    menu = Menu(width=500, height=500)
    play_clicked = menu.run()
    
    # If play was clicked, start the game
    if play_clicked:
        game = Game(width=500, height=500, cell_size=20, speed=10)
        game.run()
    
    pygame.quit()
