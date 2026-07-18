import pygame
import random

pygame.init()

X = 500
Y = 400
screen = pygame.display.set_mode((X, Y))

pygame.display.set_caption("Edi's Rock, Paper, Scissor Game")
color = (255, 255, 255)
screen.fill(color=color)
pygame.display.flip()


# funtion to reduce the images
def reduce_image_size(original_image):
    new_width = original_image.get_width() // 6
    new_height = original_image.get_height() // 6
    new_size = (new_width, new_height)
    resized_image = pygame.transform.scale(original_image, new_size)

    return resized_image


text_font = pygame.font.SysFont("Arial", 20)

rock_img = pygame.image.load("/Users/pro-3ies/Desktop/rock.jpg").convert()
new_rock_img = reduce_image_size(rock_img)
paper_img = pygame.image.load("/Users/pro-3ies/Desktop/paper.png").convert()
new_paper_img = reduce_image_size(paper_img)
scissors_img = pygame.image.load("/Users/pro-3ies/Desktop/scissors.jpg").convert()
new_s_img = reduce_image_size(scissors_img)

rock_rect = new_rock_img.get_rect(topleft=(20, 100))
paper_rect = new_paper_img.get_rect(topleft=(200, 100))
scissors_rect = new_s_img.get_rect(topleft=(350, 100))

rock_com_rect = new_rock_img.get_rect(topleft=(20, 300))
paper_com_rect = new_paper_img.get_rect(topleft=(20, 300))
scissors_com_rect = new_s_img.get_rect(topleft=(20, 300))


screen.blit(new_rock_img, rock_rect)
screen.blit(new_paper_img, paper_rect)
screen.blit(new_s_img, scissors_rect)



def draw_text(text, color, x, y):
    img = text_font.render(text, True, color)
    screen.blit(img, (x,y))

running = True
score = 0
comp_score = 0
game_list = [0,1,2]
user_choice = None

def computer_play():
    return random.choice(game_list)

def cal_score(user_choice, comp_choice):
    global score, comp_score
    if user_choice == comp_choice:
        print("It is a draw!!")
    elif user_choice == 0 and comp_choice == 1:
        comp_score+=1
    elif  user_choice == 1 and comp_choice == 0:
        score+=1  
    elif user_choice == 2 and comp_choice == 0:
        comp_score+=1
    elif user_choice == 0 and comp_choice == 2:
        score+=1
    elif user_choice == 2 and comp_choice == 1:
        score+=1    
    elif user_choice == 1 and comp_choice == 2:
        comp_score+=1                 

comp_choice = None

while running:
    screen.fill((255, 255, 255))

    draw_text("USER", (0,0,0), 20, 13)
    draw_text(f"Score : {score}", (0,0,0), 400, 13)
    draw_text(f"Computer Choice", (0,0,0), 20, 200)
    draw_text(f"Score : {comp_score}", (0,0,0), 400, 200)

    screen.blit(new_rock_img, rock_rect)
    screen.blit(new_paper_img, paper_rect)
    screen.blit(new_s_img, scissors_rect)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if rock_rect.collidepoint(event.pos):
                user_choice = 0
                comp_choice = computer_play()
                cal_score(user_choice, comp_choice)
            elif paper_rect.collidepoint(event.pos):
                user_choice = 1
                comp_choice = computer_play()
                cal_score(user_choice, comp_choice)
            elif scissors_rect.collidepoint(event.pos):
                user_choice = 2
                comp_choice = computer_play()
                cal_score(user_choice, comp_choice)

    if comp_choice == 0:
        screen.blit(new_rock_img, (20, 300))
    elif comp_choice == 1:
        screen.blit(new_paper_img, (20, 300))
    elif comp_choice == 2:
        screen.blit(new_s_img, (20, 300))

    pygame.display.update()

pygame.quit()