import pygame
import random
import time
from pygame.locals import *

#change background
def changeBackground(img):
    background = pygame.image.load(img)
    #set background size
    bg = pygame.transform.scale(background, (screen_width, screen_height))
    screen.blit(bg,(0,0))

#initialise pygame
pygame.init()
pygame.display.set_caption('Recycle Marathon')

#set the height and width of the screen
screen_width = 900
screen_height = 700
screen = pygame.display.set_mode([screen_width,screen_height])

#Player sprite (Bin)
class Bin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('bin.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (40, 60))
        self.rect = self.image.get_rect()

#Recyclable Sprites
class Recyclable(pygame.sprite.Sprite):
    def __init__(self, img):
        super().__init__()
        self.image = pygame.image.load(img).convert_alpha()
        self.image = pygame.transform.scale(self.image, (30, 30))
        self.rect = self.image.get_rect()

#Non_recyclable sprites
class Non_recyclable(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('plastic.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.rect = self.image.get_rect()

#list of images for recyclable class
images=["item1.png", "item2.png", "item3.png"]

#create sprite groups
item_list = pygame.sprite.Group()
allsprites = pygame.sprite.Group()
plastic_list = pygame.sprite.Group()

#create item for sprites
for i in range(50):
    item = Recyclable(random.choice(images))
    #set a random location for the item
    item.rect.x = random.randrange(screen_width)
    item.rect.y = random.randrange(screen_height)
    #add item to list
    item_list.add(item)
    allsprites.add(item)

#create plastic
for i in range(20):
    plastic = Non_recyclable()
    #set a random location for the plastic
    plastic.rect.x = random.randrange(screen_width)
    plastic.rect.y = random.randrange(screen_height)
    #add to plastic list
    plastic_list.add(plastic)
    allsprites.add(plastic)

#create bin
bin = Bin()
allsprites.add(bin)

#initialise essential variables
#define colour
WHITE = (255, 255, 255)
RED = (255, 0, 0)

playing = True
score = 0

#clock
clock = pygame.time.Clock()

#start time
start_time = time.time()

#font to print score on screen
myFont = pygame.font.SysFont("Times New Roman", 22)
timingFont = pygame.font.SysFont("Times New Roman", 22)
text = myFont.render("Score ="+str(0),True,WHITE)

#----Main program loop----
while playing:
    #refresh 60 times in a second
    #can be used to control speed
    clock.tick(30)

    #quit the game
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            playing = False

    #check if time > 60 seconds
    timeElapsed = time.time()-start_time
    if timeElapsed >= 60:
        if score > 50:
            text = myFont.render("    Bin Loot Successful     ",True,RED)
            #change the background
            changeBackground("winscreen.jpg")

        else:
            text = myFont.render("Better luck next time",True,WHITE)
            #change the background
            changeBackground("losescreen.jpg")
        screen.blit(text,(250,40))
    else:

        #change the background
        changeBackground("bground.png")
        countDown = timingFont.render("Time left:"+str(60-int(timeElapsed)),True,WHITE)
        screen.blit(countDown,(20,10))

        #move the bin as per key pressed
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            if bin.rect.y > 0:
                bin.rect.y -= 5
        if keys[pygame.K_DOWN]:
            if bin.rect.y < 630:
                bin.rect.y += 5
        if keys[pygame.K_LEFT]:
            if bin.rect.x > 0:
                bin.rect.x -= 5
        if keys[pygame.K_RIGHT]:
            if bin.rect.x < 850:
                bin.rect.x += 5

        #see if an item and the bin have collided
        item_hit_list = pygame.sprite.spritecollide(bin, item_list, True)
        plastic_hit_list = pygame.sprite.spritecollide(bin, plastic_list, True)

        #check the list of collisions
        for item in item_hit_list:
            score += 1
            #print(score)
            text = myFont.render("Score = "+str(score),True,WHITE)
        for plastic in plastic_hit_list:
            score -= 5
            #print(score)
            text = myFont.render("Score = "+str(score),True,WHITE)

        #print the score on the screen
        screen.blit(text,(20,50))

        #draw all the sprites
        allsprites.draw(screen)

    pygame.display.update()

pygame.quit()


#Items like food waste could be added to make the game slightly more difficult
#things like sheets of paper could be added to give the player more items to recycle
