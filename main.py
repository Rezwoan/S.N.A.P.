import pygame


class Game:
    def __init__(self):     
        pygame.init()
        pygame.display.set_caption("SNAP") #window title
        self.screen = pygame.display.set_mode((640, 480)) #window size
        self.screen.fill((255, 255, 255)) #background color
        self.clock = pygame.time.Clock() #fps clock controller

    def run(self):
        running = True
        while running:
            
            for event in pygame.event.get(): #event(click,resize,scroll,type etc.) loop
                if event.type == pygame.QUIT:
                    running = False
                    
                    
            #update the display 60 times per second
            pygame.display.update() #update the display
            self.clock.tick(60) #set fps to 60


Game().run()