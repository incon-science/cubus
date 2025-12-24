import pygame
import random
import math
import sys
import os

# Particule.py
# Système de particules : effet flocon de neige (Pygame)
# Usage: python Particule.py


# Configuration
WIDTH, HEIGHT = 800, 800
FPS = 60
MAX_PARTICLES = 100
SPAWN_PER_FRAME = 4  # ajuster la densité
GRAVITY = 0.02
WIND_BASE = 0.1  # vent moyen
WIND_VARIATION = 0.4  # variation (turbulence)

class Particle:
    def __init__(self, x, y, wind):
        # position
        self.x = x + random.uniform(-50, 50)
        self.y = y + random.uniform(-10, 10)
        # vitesse initiale (lentement vers le bas, léger horizontal)
        self.vx = random.uniform(-0.3, 0.3) + wind
        self.vy = random.uniform(0.2, 1.2)
        # taille et rotation
        self.size = random.randint(2, 7)
        self.angle = random.uniform(0, 360)
        self.spin = random.uniform(-1.5, 1.5)
        # durée de vie usada pour alpha fade (réutilisé quand sort de l'écran)
        self.lifespan = random.uniform(6.0, 12.0)
        self.age = 0.0
        # couleur blanche légèrement bleutée
        b = random.randint(220, 255)
        self.color = (b, b, 255)
        # alpha initial
        self.alpha = 255

    def update(self, dt, wind):
        # appliques forces
        # vent variable
        self.vx += (wind + random.uniform(-WIND_VARIATION, WIND_VARIATION)) * dt * 0.5
        self.vy += GRAVITY * dt
        self.x += self.vx * dt * 60
        self.y += self.vy * dt * 60
        # rotation
        self.angle += self.spin * dt * 60
        # vieillissement
        self.age += dt
        # fade progressif
        progress = self.age / self.lifespan
        self.alpha = max(0, int(255 * (1.0 - progress)))
        # retourner True si mort (out of life)
        return self.age >= self.lifespan or self.y - self.size > HEIGHT or self.alpha <= 0

    def draw(self, surf, cache_surfs):
        # utiliser surface pré-rendue selon la taille pour alpha performant
        s = cache_surfs.get(self.size)
        if s:
            img = s.copy()
            img.fill((255, 255, 255, self.alpha), special_flags=pygame.BLEND_RGBA_MULT)
            # rotation
            if abs(self.angle) > 0.1:
                img = pygame.transform.rotozoom(img, self.angle, 1.0)
            rect = img.get_rect(center=(int(self.x), int(self.y)))
            surf.blit(img, rect)
        else:
            # fallback : cercle
            col = (*self.color[:3], self.alpha)
            pygame.gfxdraw.aacircle(surf, int(self.x), int(self.y), self.size, col)
            pygame.gfxdraw.filled_circle(surf, int(self.x), int(self.y), self.size, col)


class ParticleSystem:
    def __init__(self, width, height, max_particles=MAX_PARTICLES):
        self.width = width
        self.height = height
        self.max_particles = max_particles
        self.particles = []
        self.wind = WIND_BASE
        self.time = 0.0
        self.cache_surfs = {}
        self._prepare_surfaces()

    def _prepare_surfaces(self):
        # try to load a snowflake PNG from project root or assets
        base_dir = os.path.dirname(__file__) or '.'
        candidates = [
            os.path.join(base_dir, "snowflake.png"),
            os.path.join(base_dir, "snow.png"),
            os.path.join(base_dir, "assets", "snowflake.png"),
            os.path.join(base_dir, "city_game_tileset", "snowflake.png"),
        ]

        snow_img = None
        for p in candidates:
            if os.path.exists(p):
                try:
                    snow_img = pygame.image.load(p).convert_alpha()
                    break
                except Exception:
                    snow_img = None

        if snow_img:
            # create scaled versions of the snowflake for each particle size
            for size in range(2, 12):
                # scale the source image to fit the particle size (use a multiplier for nicer detail)
                scale = max(4, size * 4)
                img = pygame.transform.smoothscale(snow_img, (scale, scale))
                surf = pygame.Surface(img.get_size(), pygame.SRCALPHA)
                surf.blit(img, (0, 0))
                self.cache_surfs[size] = surf
            return

        # fallback: créer des surfaces circulaires (ou "flocon" stylisé) pour tailles communes
        for size in range(2, 12):
            surf = pygame.Surface((size * 4, size * 4), pygame.SRCALPHA)
            cx, cy = surf.get_width() // 2, surf.get_height() // 2
            # dessin simple : cercle + 4 spikes pour effet flocon
            pygame.draw.circle(surf, (255, 255, 255, 255), (cx, cy), size)
            # spikes
            for angle in (0, 45, 90, 135):
                rad = math.radians(angle)
                x1 = cx + int(math.cos(rad) * (size + 1))
                y1 = cy + int(math.sin(rad) * (size + 1))
                x2 = cx + int(math.cos(rad) * (size * 2 + 2))
                y2 = cy + int(math.sin(rad) * (size * 2 + 2))
                pygame.draw.line(surf, (230, 230, 255, 255), (x1, y1), (x2, y2), max(1, size // 3))
            self.cache_surfs[size] = surf

    def emit(self, n=1):
        for _ in range(n):
            if len(self.particles) >= self.max_particles:
                break
            # spawn en haut (x aléatoire)
            x = random.uniform(0, self.width)
            y = -10
            p = Particle(x, y, self.wind)
            self.particles.append(p)

    def update(self, dt):
        # vent oscillant pour un effet naturel
        self.time += dt
        self.wind = WIND_BASE + math.sin(self.time * 0.2) * 0.2
        # émettre
        self.emit(SPAWN_PER_FRAME)
        # mettre à jour et retirer morts
        alive = []
        for p in self.particles:
            dead = p.update(dt, self.wind)
            if not dead:
                alive.append(p)
        self.particles = alive

    def draw(self, surf):
        for p in self.particles:
            p.draw(surf, self.cache_surfs)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Effet flocon de neige - Particule")
    clock = pygame.time.Clock()
    ps = ParticleSystem(WIDTH, HEIGHT, MAX_PARTICLES)
    bg_color = (10, 20, 40)

    running = True
    paused = False
    while running:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_LEFT:
                    ps.wind -= 0.2
                elif event.key == pygame.K_RIGHT:
                    ps.wind += 0.2
                elif event.key == pygame.K_UP:
                    # augmenter densité
                    global SPAWN_PER_FRAME
                    SPAWN_PER_FRAME = min(12, SPAWN_PER_FRAME + 1)
                elif event.key == pygame.K_DOWN:
                    SPAWN_PER_FRAME = max(0, SPAWN_PER_FRAME - 1)

        if not paused:
            ps.update(dt)

        # rendu
        screen.fill(bg_color)
        ps.draw(screen)

        # overlay simple d'instructions
        # (évite dépendance sur font système si indisponible)
        try:
            font = pygame.font.SysFont("Arial", 14)
            txt = font.render("← → vent  ↑↓ densité  SPACE pause  ESC quit", True, (200,200,220))
            screen.blit(txt, (10, HEIGHT - 24))
        except Exception:
            pass

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()