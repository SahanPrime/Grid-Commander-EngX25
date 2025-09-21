import random
import numpy as np
import math
import time
import pygame

def draw_game_screen(screen, game_state, dt):
    """Draw the main game screen"""
    # Draw Everything with enhanced visuals
    # Create background gradient
    bg_gradient = create_gradient_surface(WIDTH, HEIGHT, DARK_BLUE, NAVY)
    screen.blit(bg_gradient, (0, 0))

    # Add animated background pattern
    for i in range(0, WIDTH, 100):
        for j in range(0, HEIGHT, 100):
            alpha = int(20 * (math.sin(pulse_time + i * 0.01 + j * 0.01) + 1))
            if alpha > 0:
                pygame.draw.circle(screen, (*NEON_BLUE[:3], min(255, alpha)), (i, j), 2)

    # --- Enhanced Control Panel (Left Side) ---
    control_panel = pygame.Rect(30, 80, 420, 600)  # Increased height
    draw_glass_panel(screen, control_panel, NEON_BLUE, 15)

    # Title
    glow_color = (*NEON_CYAN, int(100 * glow_intensity))
    title_glow = large_font.render("POWER PLANT CONTROLS", True, glow_color)
    control_title = large_font.render("POWER PLANT CONTROLS", True, WHITE)
    screen.blit(title_glow, (control_panel.centerx - title_glow.get_width()//2 + 2, control_panel.top + 22))
    screen.blit(control_title, (control_panel.centerx - control_title.get_width()//2, control_panel.top + 20))

    # Hydro Plants Section
    hydro_rect = pygame.Rect(control_panel.left + 20, control_panel.top + 70, control_panel.width - 40, 180)
    draw_glass_panel(screen, hydro_rect, NEON_BLUE, 20)

    # Draw hydro title with 3D effect in blue
    hydro_title = font.render("HYDRO POWER", True, NEON_BLUE)
    hydro_shadow = font.render("HYDRO POWER", True, DARK_BLUE)
    title_height = hydro_title.get_height()
    # Draw shadow first
    screen.blit(hydro_shadow, (hydro_rect.left + 17, hydro_rect.top + 17))
    # Draw main title
    screen.blit(hydro_title, (hydro_rect.left + 15, hydro_rect.top + 15))

    # Draw hydro sliders with precise spacing
    current_y = hydro_rect.top + 15 + title_height

    for i, slider in enumerate(hydro_sliders):
        slider.slider.rect.x = hydro_rect.left + 20

        # Plant name in plain WHITE without any effects
        plant_name = font.render(slider.plant_name.title(), True, WHITE)
        plant_name_height = plant_name.get_height()

        # 2mm (8px) space after previous element
        current_y += 8

        # Draw plant name
        screen.blit(plant_name, (hydro_rect.left + 20, current_y))
        current_y += plant_name_height

        # 2mm space before slider
        current_y += 8

        # Position slider
        slider.slider.rect.y = current_y
        slider.slider.handle_rect.y = slider.slider.rect.y - 8
        slider.slider.update_position_from_value()
        slider.draw(screen, font)

        # Move to next position (slider height + spacing)
        current_y += slider.slider.rect.height + 16  # 16px (4mm) space between plants

    # Thermal Plants Section
    thermal_rect = pygame.Rect(control_panel.left + 20, control_panel.top + 270, control_panel.width - 40, 180)
    draw_glass_panel(screen, thermal_rect, ORANGE, 20)

    # Draw thermal title with 3D effect in red
    thermal_title = font.render("THERMAL POWER", True, RED)
    thermal_shadow = font.render("THERMAL POWER", True, DARK_RED)
    title_height = thermal_title.get_height()
    # Draw shadow first
    screen.blit(thermal_shadow, (thermal_rect.left + 17, thermal_rect.top + 17))
    # Draw main title
    screen.blit(thermal_title, (thermal_rect.left + 15, thermal_rect.top + 15))

    # Draw thermal sliders with precise spacing
    current_y = thermal_rect.top + 15 + title_height

    for i, slider in enumerate(thermal_sliders):
        slider.slider.rect.x = thermal_rect.left + 20

        # Plant name in plain WHITE without any effects
        plant_name = font.render(slider.plant_name.title(), True, WHITE)
        plant_name_height = plant_name.get_height()

        # 2mm (8px) space after previous element
        current_y += 8

        # Draw plant name
        screen.blit(plant_name, (thermal_rect.left + 20, current_y))
        current_y += plant_name_height

        # 2mm space before slider
        current_y += 8

        # Position slider
        slider.slider.rect.y = current_y
        slider.slider.handle_rect.y = slider.slider.rect.y - 8
        slider.slider.update_position_from_value()
        slider.draw(screen, font)

        # Move to next position (slider height + spacing)
        current_y += slider.slider.rect.height + 16  # 16px (4mm) space between plants

    # Renewable Info Section
    renew_rect = pygame.Rect(control_panel.left + 20, control_panel.top + 470, control_panel.width - 40, 120)
    draw_glass_panel(screen, renew_rect, NEON_GREEN, 20)

    renew_title = font.render("RENEWABLES (AUTO)", True, NEON_GREEN)
    screen.blit(renew_title, (renew_rect.left + 15, renew_rect.top + 15))

    # Animated renewable displays
    solar_power = power_plants['renewables']['solar']['current']
    wind_power = power_plants['renewables']['wind']['current']

    solar_bar_width = max(0, int((solar_power / 50) * 200))  # Scale to max solar capacity
    wind_bar_width = max(0, int((wind_power / 40) * 200))    # Scale to max wind capacity

    # Solar bar
    solar_bg = pygame.Rect(renew_rect.left + 20, renew_rect.top + 50, 200, 20)
    solar_fill = pygame.Rect(renew_rect.left + 20, renew_rect.top + 50, solar_bar_width, 20)
    pygame.draw.rect(screen, DARK_GRAY, solar_bg, border_radius=10)
    if solar_bar_width > 0:
        pygame.draw.rect(screen, NEON_YELLOW, solar_fill, border_radius=10)

    solar_text = small_font.render(f"Solar: {int(solar_power)} MW", True, WHITE)
    screen.blit(solar_text, (renew_rect.left + 230, renew_rect.top + 52))

    # Wind bar
    wind_bg = pygame.Rect(renew_rect.left + 20, renew_rect.top + 80, 200, 20)
    wind_fill = pygame.Rect(renew_rect.left + 20, renew_rect.top + 80, wind_bar_width, 20)
    pygame.draw.rect(screen, DARK_GRAY, wind_bg, border_radius=10)
    if wind_bar_width > 0:
        pygame.draw.rect(screen, NEON_CYAN, wind_fill, border_radius=10)

    wind_text = small_font.render(f"Wind: {int(wind_power)} MW", True, WHITE)
    screen.blit(wind_text, (renew_rect.left + 230, renew_rect.top + 82))

    # Timer for next renewable update
    remaining_update_time = max(0, 10 - int(game_state.get_phase_time() - game_state.renewable_update_time))
    renew_update_text = small_font.render(f"Next change: {remaining_update_time}s", True, LIGHT_GRAY)
    screen.blit(renew_update_text, (renew_rect.left + 20, renew_rect.top + 95))

    # --- Enhanced Graph ---
    graph_rect = pygame.Rect(480, 80, WIDTH - 580, 450)
    draw_glass_panel(screen, graph_rect, WHITE, 10)

    # Draw enhanced grid (use Y_AXIS_MAX)
    grid_lines = 5
    for i in range(grid_lines + 1):
        y_pos = graph_rect.top + (i * graph_rect.height / grid_lines)
        pygame.draw.line(screen, LIGHT_GRAY, (graph_rect.left, y_pos), (graph_rect.right, y_pos), 1)
        mw_value = int(Y_AXIS_MAX * (1 - i / grid_lines))
        mw_text = small_font.render(f"{mw_value}", True, WHITE)
        screen.blit(mw_text, (graph_rect.left - 50, y_pos - 10))

    # Time labels for 45-second phase
    time_labels_to_draw = [0, 15, 30, 45]  # Labels at 0, 15, 30, and 45 seconds
    for time_value in time_labels_to_draw:
        # Calculate the x position based on the time value
        if PHASE_TIME > 0:
            x_pos = graph_rect.left + (time_value / PHASE_TIME) * graph_rect.width
            time_text = small_font.render(f"{time_value}s", True, WHITE)
            # Center the text under the tick mark
            screen.blit(time_text, (x_pos - time_text.get_width() // 2, graph_rect.bottom + 10))

    # Draw enhanced duck curve demand line with glow effect
    if not game_state.game_over:
        points = []
        for i in range(200):  # More points for smoother curve
            seconds = (i / 199) * PHASE_TIME
            demand = get_duck_curve_value_at_time(game_state.phase, seconds)
            if Y_AXIS_MAX > 0:
                y = graph_rect.bottom - (demand / Y_AXIS_MAX) * graph_rect.height
                x = graph_rect.left + (i / 199) * graph_rect.width
                points.append((x, y))

        # Draw glow effect
        if len(points) > 1:
            for thickness in range(8, 0, -1):
                alpha = max(0, 30 - (thickness * 3))
                glow_color = (*PURPLE, alpha)
                # Create surface for glow
                glow_surf = pygame.Surface((graph_rect.width, graph_rect.height), pygame.SRCALPHA)
                adjusted_points = [(p[0] - graph_rect.left, p[1] - graph_rect.top) for p in points]
                if len(adjusted_points) > 1:
                    pygame.draw.lines(glow_surf, glow_color, False, adjusted_points, thickness)
                screen.blit(glow_surf, graph_rect.topleft)

            pygame.draw.lines(screen, NEON_PINK, False, points, 3)

        # Enhanced current position indicator
        if PHASE_TIME > 0:
            phase_progress = min(1.0, game_state.get_phase_time() / PHASE_TIME)
            indicator_x = graph_rect.left + phase_progress * graph_rect.width

            # Pulsing indicator
            indicator_alpha = int(150 + 100 * glow_intensity)
            pygame.draw.line(screen, (*NEON_YELLOW[:3], min(255, indicator_alpha)), (indicator_x, graph_rect.top), (indicator_x, graph_rect.bottom), 4)

            # Add particles at current position
            if random.random() < 0.3:
                add_particles(indicator_x, graph_rect.bottom - 20, NEON_YELLOW, 2)

        # Draw duck curve value markers
        marker_colors = [NEON_CYAN, GOLD, CORAL, PURPLE, NEON_PINK, NEON_GREEN, NEON_BLUE, NEON_YELLOW]

        for idx, marker_time in enumerate(game_state.duck_check_times):
            if marker_time <= PHASE_TIME and PHASE_TIME > 0:
                # Calculate position on graph
                marker_progress = marker_time / PHASE_TIME
                marker_x = graph_rect.left + marker_progress * graph_rect.width

                # Get duck curve value at this time
                duck_value = get_duck_curve_value_at_time(game_state.phase, marker_time)
                if Y_AXIS_MAX > 0:
                    marker_y = graph_rect.bottom - (duck_value / Y_AXIS_MAX) * graph_rect.height

                    # Draw marker circle with glow
                    marker_color = marker_colors[idx % len(marker_colors)] # Cycle through colors

                    # Glow effect
                    for radius in range(15, 5, -2):
                        alpha = max(0, 20 - (radius - 5) * 2)
                        glow_surf = pygame.Surface((radius * 4, radius * 4), pygame.SRCALPHA)
                        pygame.draw.circle(glow_surf, (*marker_color, alpha), (radius * 2, radius * 2), radius)
                        screen.blit(glow_surf, (marker_x - radius * 2, marker_y - radius * 2))

                    # Main marker
                    pygame.draw.circle(screen, marker_color, (int(marker_x), int(marker_y)), 8)
                    pygame.draw.circle(screen, WHITE, (int(marker_x), int(marker_y)), 8, 2)

                    # Value label with background
                    value_text = small_font.render(f"{int(duck_value)}MW", True, WHITE)
                    time_text = small_font.render(f"{int(marker_time)}s", True, LIGHT_GRAY)

                    # Background for text
                    text_bg = pygame.Rect(marker_x - 25, marker_y - 40, 50, 30)
                    draw_glass_panel(screen, text_bg, marker_color, 50)

                    # Draw text
                    screen.blit(value_text, (marker_x - value_text.get_width()//2, marker_y - 38))
                    screen.blit(time_text, (marker_x - time_text.get_width()//2, marker_y - 20))

    # NEW: Draw real-time generation line using timeline data
    if len(game_state.generation_timeline) > 1:
        points = []
        for time_point, gen_value in game_state.generation_timeline:
            # Convert time to x position on graph
            if PHASE_TIME > 0:
                progress = max(0.0, min(1.0, time_point / PHASE_TIME))
                x = graph_rect.left + progress * graph_rect.width
                if Y_AXIS_MAX > 0:
                    y = graph_rect.bottom - (gen_value / Y_AXIS_MAX) * graph_rect.height
                    points.append((x, y))

        if len(points) > 1:
            # Glow effect for generation line
            for thickness in range(6, 0, -1):
                alpha = max(0, 40 - (thickness * 5))
                glow_color = (*NEON_GREEN, alpha)
                glow_surf = pygame.Surface((graph_rect.width, graph_rect.height), pygame.SRCALPHA)
                adjusted_points = [(p[0] - graph_rect.left, p[1] - graph_rect.top) for p in points]
                if len(adjusted_points) > 1:
                    pygame.draw.lines(glow_surf, glow_color, False, adjusted_points, thickness)
                screen.blit(glow_surf, graph_rect.topleft)

            pygame.draw.lines(screen, NEON_GREEN, False, points, 3)

    # Enhanced current demand/generation indicators
    if game_state.demand_history and game_state.generation_timeline:
        current_demand = game_state.demand_history[-1]
        current_generation = game_state.generation_timeline[-1][1] if game_state.generation_timeline else 0

        if Y_AXIS_MAX > 0:
            demand_y = graph_rect.bottom - (current_demand / Y_AXIS_MAX) * graph_rect.height
            gen_y = graph_rect.bottom - (current_generation / Y_AXIS_MAX) * graph_rect.height
            demand_x = graph_rect.right - 20
            gen_x = graph_rect.right - 50

            # Pulsing circles with glow
            pulse_size = max(4, 8 + int(4 * glow_intensity))

            # Demand indicator
            pygame.draw.circle(screen, RED, (demand_x, demand_y), pulse_size + 4)
            pygame.draw.circle(screen, RED, (demand_x, demand_y), pulse_size)
            pygame.draw.circle(screen, WHITE, (demand_x, demand_y), max(1, pulse_size - 2), 2)

            # Generation indicator
            pygame.draw.circle(screen, GREEN, (gen_x, gen_y), pulse_size + 4)
            pygame.draw.circle(screen, NEON_GREEN, (gen_x, gen_y), pulse_size)
            pygame.draw.circle(screen, WHITE, (gen_x, gen_y), max(1, pulse_size - 2), 2)

    # --- Frequency Display Panel ---
    frequency_rect = pygame.Rect(graph_rect.left, graph_rect.bottom + 30, graph_rect.width, 150)
    draw_glass_panel(screen, frequency_rect, PURPLE, 20)

    freq_title = large_font.render("GRID FREQUENCY", True, NEON_PINK)
    screen.blit(freq_title, (frequency_rect.left + 20, frequency_rect.top + 15))

    # Draw frequency meter
    freq_bg = pygame.Rect(frequency_rect.left + 20, frequency_rect.top + 60, frequency_rect.width - 40, 30)
    pygame.draw.rect(screen, DARK_GRAY, freq_bg, border_radius=15)

    # Draw acceptable range with GREEN
    freq_range_width = FREQUENCY_RANGE[1] - FREQUENCY_RANGE[0]
    if freq_range_width > 0:
        range_width = freq_bg.width * freq_range_width / (51 - 49)
        range_start = freq_bg.left + (FREQUENCY_RANGE[0] - 49) / (51 - 49) * freq_bg.width
        range_rect = pygame.Rect(range_start, freq_bg.top, range_width, freq_bg.height)
        pygame.draw.rect(screen, (*NEON_GREEN[:3], 100), range_rect, border_radius=15)

    # Draw current frequency indicator
    if game_state.current_frequency >= 49 and game_state.current_frequency <= 51:
        freq_pos = freq_bg.left + (game_state.current_frequency - 49) / (51 - 49) * freq_bg.width
        freq_pos = max(freq_bg.left, min(freq_bg.right, freq_pos))
        pygame.draw.line(screen, WHITE, (freq_pos, freq_bg.top - 5), (freq_pos, freq_bg.bottom + 5), 4)

    # Draw frequency value with enhanced visibility
    if not game_state.frequency_warning:
        # Create shadow effect
        shadow_offset = 2
        shadow_text = xl_font.render(f"{game_state.current_frequency:.2f} Hz", True, TEXT_SHADOW)
        main_text = xl_font.render(f"{game_state.current_frequency:.2f} Hz", True, RICH_BLACK)

        # Draw shadow first
        screen.blit(shadow_text, (frequency_rect.centerx - shadow_text.get_width()//2 + shadow_offset,
                                frequency_rect.top + 45 + shadow_offset))
        # Draw main text
        screen.blit(main_text, (frequency_rect.centerx - main_text.get_width()//2,
                               frequency_rect.top + 45))
    else:
        # Warning state with enhanced visibility
        shadow_text = xl_font.render(f"{game_state.current_frequency:.2f} Hz", True, DARK_RED)
        main_text = xl_font.render(f"{game_state.current_frequency:.2f} Hz", True, RED)

        screen.blit(shadow_text, (frequency_rect.centerx - shadow_text.get_width()//2 + 2,
                                frequency_rect.top + 47))
        screen.blit(main_text, (frequency_rect.centerx - main_text.get_width()//2,
                               frequency_rect.top + 45))

    # Draw range labels
    min_text = small_font.render("49.0", True, LIGHT_GRAY)
    max_text = small_font.render("51.0", True, LIGHT_GRAY)
    screen.blit(min_text, (freq_bg.left - min_text.get_width()//2, freq_bg.bottom + 5))
    screen.blit(max_text, (freq_bg.right - max_text.get_width()//2, freq_bg.bottom + 5))

    # Draw acceptable range label
    range_text = small_font.render(f"Acceptable: {FREQUENCY_RANGE[0]} - {FREQUENCY_RANGE[1]} Hz", True, LIGHT_GRAY)
    screen.blit(range_text, (frequency_rect.left + 20, frequency_rect.bottom - 25))

    # --- Duck Curve Matching Results Panel ---
    if game_state.phase_completed or game_state.game_over:
        match_results_rect = pygame.Rect(30, 940, 420, 180)
        draw_glass_panel(screen, match_results_rect, NEON_GREEN, 20)

        match_title = large_font.render("PHASE RESULTS", True, NEON_GREEN)
        screen.blit(match_title, (match_results_rect.left + 20, match_results_rect.top + 15))

        # Show frequency result
        freq_ok = FREQUENCY_RANGE[0] <= game_state.current_frequency <= FREQUENCY_RANGE[1]
        freq_status = "Within Range" if freq_ok else "Out of Range"
        freq_text = font.render(f"Frequency: {freq_status}", True, NEON_GREEN if freq_ok else RED)
        screen.blit(freq_text, (match_results_rect.left + 20, match_results_rect.top + 60))

        # Show final frequency value
        final_freq_text = font.render(f"Final: {game_state.current_frequency:.2f} Hz", True, WHITE)
        screen.blit(final_freq_text, (match_results_rect.left + 20, match_results_rect.top + 90))

        # Show requirement for next phase
        if freq_ok:
            req_text = font.render("Frequency stable! Level complete!", True, NEON_GREEN)
        else:
            req_text = font.render("Keep frequency between 49.8-50.2 Hz to advance", True, RED)
        screen.blit(req_text, (match_results_rect.left + 20, match_results_rect.bottom - 60))

    # Phase Completion Animation
    if game_state.phase_completed and not game_state.game_over:
        # ensure completion_animation_time is valid
        if game_state.completion_animation_time > 0:
            animation_time = time.time() - game_state.completion_animation_time
        else:
            animation_time = 0.0

        if animation_time < 3.0:  # show animation for 3 seconds
            # Animated completion message
            bounce = abs(math.sin(animation_time * 6)) * 20
            alpha = int(255 * max(0, 1 - (animation_time / 3.0)))

            complete_panel = pygame.Rect(WIDTH//2 - 300, 400 - bounce, 600, 100)
            panel_surface = pygame.Surface((complete_panel.width, complete_panel.height), pygame.SRCALPHA)
            panel_surface.fill((*NEON_GREEN, int(alpha / 3)))
            draw_rounded_rect(panel_surface, (*NEON_GREEN, int(alpha / 2)), panel_surface.get_rect(), 20)
            screen.blit(panel_surface, complete_panel.topleft)

            # show human-friendly phase number
            complete_text = large_font.render(f"PHASE {game_state.phase + 1} COMPLETED!", True, (*NEON_GREEN, alpha))

            # Show frequency stability message
            freq_text = font.render(f"Frequency stable at {game_state.current_frequency:.2f} Hz!", True, (*GOLD, alpha))
            screen.blit(freq_text, (complete_panel.centerx - freq_text.get_width()//2, complete_panel.top + 60))

            screen.blit(complete_text, (complete_panel.centerx - complete_text.get_width()//2, complete_panel.top + 20))

            # Add celebration particles
            if random.random() < 0.7:
                add_particles(complete_panel.centerx + random.randint(-100, 100), complete_panel.centery, GOLD, 2)
        else:
            # animation finished
            game_state.phase_completed = False
            # only advance phase when game not won (prevents advancing past final)
            if not game_state.game_won:
                # advance phase properly and reset timer
                game_state.next_phase()
                game_state.phase_start_time = time.time()

    # Draw particles
    for particle in particles:
        particle.draw(screen)

    # --- Enhanced Branding Footer ---
    footer_rect = pygame.Rect(0, HEIGHT - 140, WIDTH, 140)
    footer_gradient = create_gradient_surface(WIDTH, 140, NAVY, BLACK)
    screen.blit(footer_gradient, footer_rect.topleft)
    draw_rounded_rect(screen, (*NEON_BLUE[:3], 30), footer_rect, 0)

    # Enhanced branding with glow effects
    pes_glow_color = (*NEON_YELLOW, int(80 + 40 * glow_intensity))
    pes_text_glow = title_font.render("Power and Energy Society", True, pes_glow_color)
    pes_text = title_font.render("Power and Energy Society", True, WHITE)

    screen.blit(pes_text_glow, (WIDTH//2 - pes_text_glow.get_width()//2 + 2, HEIGHT - 122))
    screen.blit(pes_text, (WIDTH//2 - pes_text.get_width()//2, HEIGHT - 120))

    uni_text = large_font.render("University of Peradeniya Student Chapter", True, LIGHT_GRAY)
    screen.blit(uni_text, (WIDTH//2 - uni_text.get_width()//2, HEIGHT - 75))

    # Game title with version
    game_title_glow = font.render("Grid Commander EngX2025  - Frequency Mode", True, (*NEON_CYAN, int(100 + 50 * glow_intensity)))
    game_title = font.render("Grid Commander EngX2025  - Frequency Mode", True, WHITE)
    screen.blit(game_title_glow, (WIDTH//2 - game_title_glow.get_width()//2 + 1, HEIGHT - 41))
    screen.blit(game_title, (WIDTH//2 - game_title.get_width()//2, HEIGHT - 40))

    # Performance indicator
    fps_text = small_font.render(f"FPS: {int(clock.get_fps())}", True, LIGHT_GRAY)
    screen.blit(fps_text, (WIDTH - 100, 20))

    # Add instruction text for new players (only draws during the first 5 seconds)
    if game_state.get_phase_time() < 5 and not game_state.game_over:
        instruction_alpha = int(255 * max(0, 1 - game_state.get_phase_time() / 5))
        instruction_text = font.render("Balance supply and demand to maintain 50Hz frequency!", True, (*WHITE, instruction_alpha))
        instruction_bg = pygame.Rect(WIDTH//2 - 300, 50, 600, 40)
        instruction_surface = pygame.Surface((instruction_bg.width, instruction_bg.height), pygame.SRCALPHA)
        instruction_surface.fill((*BLACK, int(instruction_alpha // 2)))
        screen.blit(instruction_surface, instruction_bg.topleft)
        screen.blit(instruction_text, (WIDTH//2 - instruction_text.get_width()//2, 60))

    # Draw phase and time information (runs every frame)
    if not game_state.paused and not game_state.game_over:
        draw_phase_info(screen, game_state)

def draw_game_over_screen(screen, game_state, dt):
    """Draw the game over screen"""
    # Draw game screen as background
    draw_game_screen(screen, game_state, dt)

    # Create animated overlay
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    if game_state.completion_animation_time > 0:
        overlay_alpha = int(200 * min(1.0, (time.time() - game_state.completion_animation_time) * 2))
    else:
        overlay_alpha = 200
    overlay.fill((0, 0, 0, overlay_alpha))
    screen.blit(overlay, (0, 0))

    # Main result panel
    result_panel = pygame.Rect(WIDTH//2 - 400, HEIGHT//2 - 200, 800, 400)
    draw_glass_panel(screen, result_panel, NEON_CYAN, 30)

    if game_state.game_won:
        # Victory animation
        victory_color = (*NEON_GREEN, int(255 * (0.7 + 0.3 * glow_intensity)))
        result_text = xl_font.render("VICTORY!", True, victory_color)
        subtitle = large_font.render("Grid Commander Mastered!", True, WHITE)

        # Add victory particles
        if random.random() < 0.5:
            add_particles(WIDTH//2 + random.randint(-200, 200), HEIGHT//2 - 100, GOLD, 3)
    else:
        result_text = xl_font.render("GRID INSTABILITY", True, RED)
        subtitle = large_font.render("Frequency Out of Range", True, WHITE)

        # Show reason for failure
        freq_ok = FREQUENCY_RANGE[0] <= game_state.current_frequency <= FREQUENCY_RANGE[1]
        if not freq_ok:
            reason_text = font.render(f"Frequency was {game_state.current_frequency:.2f} Hz (needed 49.8-50.2 Hz)", True, LIGHT_GRAY)
        else:
            reason_text = font.render("Failed to maintain stable frequency", True, LIGHT_GRAY)
        screen.blit(reason_text, (WIDTH//2 - reason_text.get_width()//2, HEIGHT//2 + 30))

    # Enhanced final score display
    final_score_bg = pygame.Rect(WIDTH//2 - 150, HEIGHT//2 - 50, 300, 80)
    draw_glass_panel(screen, final_score_bg, GOLD, 20)

    score_label = font.render("Final Score:", True, WHITE)
    score_display = xl_font.render(f"{game_state.score}/5", True, GOLD)

    screen.blit(result_text, (WIDTH//2 - result_text.get_width()//2, HEIGHT//2 - 150))
    screen.blit(subtitle, (WIDTH//2 - subtitle.get_width()//2, HEIGHT//2 - 100))
    screen.blit(score_label, (WIDTH//2 - score_label.get_width()//2, HEIGHT//2 - 40))
    screen.blit(score_display, (WIDTH//2 - score_display.get_width()//2, HEIGHT//2 - 10))

    # Restart instruction with glow
    restart_glow = large_font.render("Press R to Restart or ESC for Menu", True, (*NEON_CYAN, int(150 + 100 * glow_intensity)))
    restart_text = large_font.render("Press R to Restart or ESC for Menu", True, WHITE)
    screen.blit(restart_glow, (WIDTH//2 - restart_glow.get_width()//2 + 2, HEIGHT//2 + 102))
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 100))


# Initialize Pygame
pygame.init()

# Screen dimensions - Full HD
WIDTH, HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("Grid Commander EngX2025 - Frequency Mode")

# Enhanced Color Palette with gradients and modern colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 82, 82)
GREEN = (82, 255, 82)
BLUE = (82, 82, 255)
YELLOW = (255, 235, 59)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)
LIGHT_BLUE = (173, 216, 230)
DARK_BLUE = (13, 27, 42)
DARK_RED = (139, 0, 0)
LIGHT_GRAY = (230, 230, 230)
DARK_GRAY = (45, 45, 45)
MEDIUM_GRAY = (100, 100, 100)
PURPLE = (156, 39, 176)
GOLD = (255, 193, 7)
EMERALD = (76, 175, 80)
CORAL = (255, 127, 80)
NAVY = (25, 25, 112)
# Fixed: Remove alpha from basic color definitions
GLASS_WHITE = (255, 255, 255)
GLASS_DARK = (0, 0, 0)

# Neon colors for futuristic look
NEON_BLUE = (0, 191, 255)
NEON_GREEN = (57, 255, 20)
NEON_PINK = (255, 20, 147)
NEON_CYAN = (0, 255, 255)
NEON_YELLOW = (255, 255, 0)

# Add this new color
DEEP_BLACK = (20, 20, 30)  # Slightly bluish black for better visibility
RICH_BLACK = (40, 44, 52)  # A softer black
TEXT_SHADOW = (20, 20, 20)  # Semi-transparent dark shadow

# Game parameters
clock = pygame.time.Clock()
FPS = 60  # Increased for smoother animations

PHASE_COUNT = 5
PHASE_TIME = 45
# Graph Y axis maximum (accommodate larger sine curve values)
Y_AXIS_MAX = 2000

# Constants for safe calculations
MIN_DIVISION_THRESHOLD = 0.0001

# Per-phase demand ranges with realistic grid scale progression
PHASE_DEMAND_RANGES = {
    0: (200, 500),    # Phase 1: Small grid - moderate swings
    1: (300, 650),    # Phase 2: Regional grid - solar effects
    2: (650, 950),    # Phase 3: Large grid - industrial complexity
    3: (750, 1300),   # Phase 4: Major grid - renewable intermittency
    4: (850, 1600),   # Phase 5: Mega grid - extreme volatility
}

# Total game time
TOTAL_GAME_TIME = PHASE_TIME * PHASE_COUNT

# Frequency parameters - tighter for realism
INITIAL_FREQUENCY = 50.0  # Hz
FREQUENCY_RANGE = (49.8, 50.2)  # Tighter range for higher difficulty
FREQUENCY_CHANGE_RATE = 0.08  # Faster frequency response to imbalance

# Animation variables
pulse_time = 0
glow_intensity = 0

# Simplified Power Plant Parameters
power_plants = {
    "hydro": {
        "Plant A": {"max_capacity": 300, "current": 0, "cost": 1, "type": "reservoir", "color": NEON_BLUE},
        "Plant B": {"max_capacity": 200, "current": 0, "cost": 1, "type": "reservoir", "color": LIGHT_BLUE},
    },
    "thermal": {
        "Plant C": {"max_capacity": 900, "current": 0, "cost": 8, "type": "coal", "color": ORANGE},
        "Plant D": {"max_capacity": 300, "current": 0, "cost": 15, "type": "oil", "color": RED},
    },
    "renewables": {
        "solar": {"max_capacity": 50, "current": 0, "cost": 0, "type": "intermittent", "color": NEON_YELLOW},
        "wind": {"max_capacity": 40, "current": 0, "cost": 0, "type": "intermittent", "color": NEON_CYAN},
    }
}

# Weather types and their effects
WEATHER_TYPES = {
    "rainy": {"hydro_multiplier": 1.0, "solar_multiplier": 0.5, "name": "Rainy Season", "color": NEON_BLUE, "icon": "Rain"},
    "sunny": {"hydro_multiplier": 0.5, "solar_multiplier": 1.2, "name": "Sunny Weather", "color": NEON_YELLOW, "icon": "Sun"},
    "dry": {"hydro_multiplier": 0.1, "solar_multiplier": 0.8, "name": "Dry Season", "color": ORANGE, "icon": "Dry"}
}

# Duck curve patterns with phase shifts and scaling from 150-1500 MW
DUCK_CURVES = [
    # Phase 1: Easy (150-350 MW range)
    lambda t: 250 + 80 * math.sin((t - 8) * math.pi / 8) + 50 * math.sin((t - 18) * math.pi / 6),
    # Phase 2: Medium (200-500 MW range)
    lambda t: 350 + 120 * math.sin((t - 7) * math.pi / 7) + 80 * math.sin((t - 17) * math.pi / 5),
    # Phase 3: Hard (300-800 MW range)
    lambda t: 550 + 180 * math.sin((t - 6) * math.pi / 6) + 120 * math.sin((t - 16) * math.pi / 4),
    # Phase 4: Very Hard (400-1200 MW range)
    lambda t: 800 + 280 * math.sin((t - 5) * math.pi / 5) + 180 * math.sin((t - 15) * math.pi / 3),
    # Phase 5: Extreme (500-1500 MW range)
    lambda t: 1000 + 350 * math.sin((t - 4) * math.pi / 4) + 250 * math.sin((t - 14) * math.pi / 2)
]

def draw_rounded_rect(surface, color, rect, radius):
    """Draw a rounded rectangle"""
    pygame.draw.rect(surface, color, rect, border_radius=radius)

def draw_glow_rect(surface, color, rect, glow_size=10):
    """Draw a rectangle with glow effect"""
    for i in range(glow_size):
        alpha = 255 - (i * 25)
        if alpha <= 0:
            break
        glow_color = (*color[:3], max(0, min(255, alpha)))
        glow_rect = rect.inflate(i * 2, i * 2)
        s = pygame.Surface((glow_rect.width, glow_rect.height), pygame.SRCALPHA)
        draw_rounded_rect(s, glow_color, pygame.Rect(0, 0, glow_rect.width, glow_rect.height), 15)
        surface.blit(s, glow_rect.topleft)

def create_gradient_surface(width, height, color1, color2, vertical=True):
    """Create a gradient surface"""
    surface = pygame.Surface((width, height))
    dimension = height if vertical else width
    if dimension <= 0:
        return surface

    for i in range(dimension):
        ratio = i / dimension
        r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
        g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
        b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
        if vertical:
            pygame.draw.line(surface, (r, g, b), (0, i), (width, i))
        else:
            pygame.draw.line(surface, (r, g, b), (i, 0), (i, height))
    return surface

def draw_glass_panel(surface, rect, base_color=(255, 255, 255), alpha=30):
    """Draw a glassmorphism panel"""
    # Create glass surface
    glass_surface = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    glass_surface.fill((*base_color[:3], alpha))

    # Add subtle border
    pygame.draw.rect(glass_surface, (*WHITE, 60), glass_surface.get_rect(), 2, border_radius=15)

    # Blit to main surface
    surface.blit(glass_surface, rect.topleft)

def get_duck_curve_value_at_time(phase, seconds):
    """Get duck curve value at specific time in phase (0-45 seconds)"""
    # Clamp seconds to valid phase range
    s = max(0.0, min(PHASE_TIME, seconds))
    # Convert seconds to time representation for curves
    time_value = s

    try:
        curve_value = DUCK_CURVES[phase](time_value) if 0 <= phase < len(DUCK_CURVES) else 400
    except (IndexError, TypeError):
        curve_value = 400

    # Return raw curve value without range clamping
    return max(0, curve_value)  # Only ensure non-negative

def generate_random_checkpoints(num_points, min_time=3, max_time=42, min_spacing=3, phase=0):
    """Generates a sorted list of random, non-overlapping checkpoint times with phase-specific difficulty."""
    if num_points == 0:
        return []

    # Adjust spacing based on phase difficulty
    phase_spacing = {
        0: 5,  # Phase 1: 5s minimum spacing - easy
        1: 4,  # Phase 2: 4s minimum spacing - moderate
        2: 3,  # Phase 3: 3s minimum spacing - challenging
        3: 2,  # Phase 4: 2s minimum spacing - difficult
        4: 1.5 # Phase 5: 1.5s minimum spacing - extreme
    }

    min_spacing = phase_spacing.get(phase, min_spacing)

    # Ensure the requested number of points can fit in the time range with the given spacing
    available_range = max_time - min_time
    required_space = (num_points - 1) * min_spacing  # Space between points

    if required_space > available_range:
        # If not possible, reduce spacing or number of points
        if num_points > 1:
            min_spacing = max(1.0, available_range / (num_points - 1))
        else:
            min_spacing = 1.0

    points = []
    attempts = 0
    max_attempts = num_points * 20  # More attempts for tighter spacing

    # For higher phases, bias checkpoints toward rapid change areas
    rapid_change_zones = []
    if phase >= 2:  # Add complexity zones for phases 3+
        rapid_change_zones = [
            (8, 12),   # Morning ramp period
            (16, 20),  # Evening peak period
            (12, 15)   # Midday solar transition
        ]

    while len(points) < num_points and attempts < max_attempts:
        if rapid_change_zones and random.random() < 0.6:  # 60% chance to pick from rapid zones
            zone = random.choice(rapid_change_zones)
            point = random.uniform(max(min_time, zone[0]), min(max_time, zone[1]))
        else:
            point = random.uniform(min_time, max_time)

        # Check for minimum spacing with existing points
        if all(abs(point - p) >= min_spacing for p in points):
            points.append(point)
        attempts += 1

    return sorted(points)

# Enhanced Slider class for interactive controls
class Slider:
    def __init__(self, x, y, width, height, min_val, max_val, initial, color, label):
        self.rect = pygame.Rect(x, y, width, height)
        self.handle_rect = pygame.Rect(x, y - 8, 24, height + 16)
        self.min_val = min_val
        self.max_val = max_val
        self.value = initial
        self.color = color
        self.label = label
        self.dragging = False
        self.hover = False
        self.glow_alpha = 0
        self.update_position_from_value()

    def update_position_from_value(self):
        if abs(self.max_val - self.min_val) > MIN_DIVISION_THRESHOLD:
            percentage = (self.value - self.min_val) / (self.max_val - self.min_val)
            self.handle_rect.centerx = self.rect.left + percentage * self.rect.width

    def update_value_from_position(self):
        if self.rect.width > MIN_DIVISION_THRESHOLD:
            percentage = (self.handle_rect.centerx - self.rect.left) / self.rect.width
            percentage = max(0, min(1, percentage))
            self.value = self.min_val + percentage * (self.max_val - self.min_val)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.handle_rect.collidepoint(event.pos):
                self.dragging = True
        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION:
            self.hover = self.handle_rect.collidepoint(event.pos)
            if self.dragging:
                self.handle_rect.centerx = max(self.rect.left, min(self.rect.right, event.pos[0]))
                self.update_value_from_position()

    def update_animation(self, dt):
        # Update glow animation
        if self.hover or self.dragging:
            self.glow_alpha = min(255, self.glow_alpha + 300 * dt)
        else:
            self.glow_alpha = max(0, self.glow_alpha - 200 * dt)

    def draw(self, surface, font):
        # Draw slider track with gradient
        if self.rect.width > 0 and self.rect.height > 0:
            track_gradient = create_gradient_surface(self.rect.width, self.rect.height, DARK_GRAY, MEDIUM_GRAY, False)
            surface.blit(track_gradient, self.rect.topleft)
            draw_rounded_rect(surface, DARK_GRAY, self.rect, 10)

        # Draw filled portion
        if abs(self.max_val - self.min_val) > MIN_DIVISION_THRESHOLD:
            filled_width = int((self.value - self.min_val) / (self.max_val - self.min_val) * self.rect.width)
            if filled_width > 0:
                filled_rect = pygame.Rect(self.rect.left, self.rect.top, filled_width, self.rect.height)
                filled_gradient = create_gradient_surface(filled_width, self.rect.height, self.color,
                                                        tuple(min(255, c + 50) for c in self.color), False)
                surface.blit(filled_gradient, filled_rect.topleft)

        # Draw glow effect for handle
        if self.glow_alpha > 0:
            glow_surface = pygame.Surface((self.handle_rect.width + 20, self.handle_rect.height + 20), pygame.SRCALPHA)
            glow_rect = pygame.Rect(10, 10, self.handle_rect.width, self.handle_rect.height)
            pygame.draw.ellipse(glow_surface, (*self.color, int(self.glow_alpha * 0.3)), glow_rect.inflate(10, 10))
            surface.blit(glow_surface, (self.handle_rect.x - 10, self.handle_rect.y - 10))

        # Draw slider handle with 3D effect
        # Shadow
        shadow_rect = self.handle_rect.copy()
        shadow_rect.move_ip(2, 2)
        pygame.draw.ellipse(surface, BLACK, shadow_rect)

        # Main handle
        if self.handle_rect.width > 0 and self.handle_rect.height > 0:
            handle_gradient = create_gradient_surface(self.handle_rect.width, self.handle_rect.height,
                                                    tuple(min(255, c + 30) for c in self.color), self.color)
            handle_surface = pygame.Surface((self.handle_rect.width, self.handle_rect.height), pygame.SRCALPHA)
            handle_surface.blit(handle_gradient, (0, 0))
            pygame.draw.ellipse(handle_surface, self.color, handle_surface.get_rect())
            pygame.draw.ellipse(handle_surface, WHITE, handle_surface.get_rect(), 2)
            surface.blit(handle_surface, self.handle_rect.topleft)

        # Draw label with shadow effect
        shadow_text = font.render(f"{self.label}: {int(self.value)} MW", True, BLACK)
        label_text = font.render(f"{self.label}: {int(self.value)} MW", True, WHITE)
        surface.blit(shadow_text, (self.rect.x + 1, self.rect.y - 31))
        surface.blit(label_text, (self.rect.x, self.rect.y - 32))

# Power Plant Slider Class
class PowerPlantSlider:
    def __init__(self, x, y, width, height, plant_type, plant_name, color):
        self.plant_data = power_plants[plant_type][plant_name]
        self.plant_name = plant_name
        self.plant_type = plant_type
        self.slider = Slider(x, y, width, height, 0, self.plant_data["max_capacity"],
                            self.plant_data["current"], color, f"{plant_name.title()}")

    def update(self, dt):
        self.plant_data["current"] = self.slider.value
        self.slider.update_animation(dt)

    def draw(self, surface, font):
        self.slider.draw(surface, font)

        # Draw capacity info
        capacity_text = pygame.font.Font(None, 20).render(f"Max: {self.plant_data['max_capacity']}MW", True, LIGHT_GRAY)
        surface.blit(capacity_text, (self.slider.rect.right + 10, self.slider.rect.y + 5))

    def handle_event(self, event):
        self.slider.handle_event(event)

# Create power plant sliders with better spacing
hydro_sliders = [
    PowerPlantSlider(100, 180, 350, 30, "hydro", "Plant A", power_plants["hydro"]["Plant A"]["color"]),
    PowerPlantSlider(100, 250, 350, 30, "hydro", "Plant B", power_plants["hydro"]["Plant B"]["color"]),
]

thermal_sliders = [
    PowerPlantSlider(100, 320, 350, 30, "thermal", "Plant C", power_plants["thermal"]["Plant C"]["color"]),
    PowerPlantSlider(100, 390, 350, 30, "thermal", "Plant D", power_plants["thermal"]["Plant D"]["color"]),
]

# Enhanced Fonts
title_font = pygame.font.Font(None, 56)
font = pygame.font.Font(None, 32)
small_font = pygame.font.Font(None, 24)
large_font = pygame.font.Font(None, 42)
xl_font = pygame.font.Font(None, 72)

# Game states
GAME_STATE_MENU = 0
GAME_STATE_PLAYING = 1
GAME_STATE_PAUSED = 2
GAME_STATE_GAME_OVER = 3

# Menu button class
class MenuButton:
    def __init__(self, x, y, width, height, text, color, hover_color, text_color=WHITE):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.hovered = False
        self.glow_alpha = 0

    def update(self, mouse_pos, dt):
        self.hovered = self.rect.collidepoint(mouse_pos)
        if self.hovered:
            self.glow_alpha = min(255, self.glow_alpha + 300 * dt)
        else:
            self.glow_alpha = max(0, self.glow_alpha - 200 * dt)

    def draw(self, surface, font):
        # Draw glow effect when hovered
        if self.glow_alpha > 0:
            glow_surface = pygame.Surface((self.rect.width + 20, self.rect.height + 20), pygame.SRCALPHA)
            glow_rect = pygame.Rect(10, 10, self.rect.width, self.rect.height)
            pygame.draw.rect(glow_surface, (*self.hover_color, int(self.glow_alpha * 0.3)), glow_rect, border_radius=15)
            surface.blit(glow_surface, (self.rect.x - 10, self.rect.y - 10))

        # Draw button background
        button_color = self.hover_color if self.hovered else self.color
        draw_rounded_rect(surface, button_color, self.rect, 15)

        # Draw border
        pygame.draw.rect(surface, WHITE, self.rect, 3, border_radius=15)

        # Draw text
        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def is_clicked(self, mouse_pos, mouse_pressed):
        return self.rect.collidepoint(mouse_pos) and mouse_pressed

# Game state
class GameState:
    def __init__(self):
        self.running = True
        self.current_state = GAME_STATE_MENU  # Start with menu
        self.paused = False
        self.game_over = False
        self.score = 0
        self.phase = 0
        self.start_time = time.time()
        self.phase_start_time = time.time()
        self.current_weather = "rainy"
        self.time_in_phase = 0
        self.demand_history = []
        self.generation_history = []
        # NEW: Store generation with timestamps for real-time curve drawing
        self.generation_timeline = []  # Each entry: (time_seconds, generation_value)
        self.phase_completed = False
        self.game_won = False
        self.completion_animation_time = 0.0  # Fixed: Initialize to 0.0
        self.renewable_update_time = 0
        self.current_solar_output = random.uniform(10, 30)  # Initial random solar output
        self.current_wind_output = random.uniform(15, 25)   # Initial random wind output

        # Frequency tracking
        self.current_frequency = INITIAL_FREQUENCY
        self.frequency_history = []
        self.frequency_warning = False

        # Track duck curve matching with more aggressive checkpoints for higher phases
        self.points_per_phase = {
            0: 4,  # Phase 1: 4 checkpoints - manageable
            1: 5,  # Phase 2: 5 checkpoints - moderate
            2: 6,  # Phase 3: 6 checkpoints - challenging
            3: 8,  # Phase 4: 8 checkpoints - difficult
            4: 10  # Phase 5: 10 checkpoints - extreme
        }

        num_points = self.points_per_phase.get(self.phase, 3)  # Default fallback
        self.duck_check_times = generate_random_checkpoints(num_points, phase=self.phase)

        self.freq_jump_done = [False for _ in self.duck_check_times]
        self.matching_mode = [False for _ in self.duck_check_times]

    def start_game(self):
        """Initialize a new game"""
        self.current_state = GAME_STATE_PLAYING
        self.paused = False
        self.game_over = False
        self.score = 0
        self.phase = 0
        self.start_time = time.time()
        self.phase_start_time = time.time()
        self.current_weather = "rainy"
        self.time_in_phase = 0
        self.demand_history = []
        self.generation_history = []
        self.generation_timeline = []
        self.phase_completed = False
        self.game_won = False
        self.completion_animation_time = 0.0
        self.renewable_update_time = 0
        self.current_solar_output = random.uniform(10, 30)
        self.current_wind_output = random.uniform(15, 25)
        self.current_frequency = INITIAL_FREQUENCY
        self.frequency_history = []
        self.frequency_warning = False

        num_points = self.points_per_phase.get(self.phase, 3)
        self.duck_check_times = generate_random_checkpoints(num_points, phase=self.phase)
        self.freq_jump_done = [False for _ in self.duck_check_times]
        self.matching_mode = [False for _ in self.duck_check_times]

        # Reset power plants
        for plant_type in power_plants:
            for plant in power_plants[plant_type].values():
                plant["current"] = 0

    def get_elapsed_time(self):
        return time.time() - self.start_time

    def get_phase_time(self):
        return time.time() - self.phase_start_time

    def next_phase(self):
        self.phase += 1

        # Generate new random checkpoints for the new phase
        num_points = self.points_per_phase.get(self.phase, 6) # Default to 6 for safety
        self.duck_check_times = generate_random_checkpoints(num_points, phase=self.phase)

        self.freq_jump_done = [False for _ in self.duck_check_times]
        self.matching_mode = [False for _ in self.duck_check_times]
        self.phase_completed = False
        self.completion_animation_time = 0.0  # Fixed: Reset properly
        self.renewable_update_time = 0
        self.current_solar_output = random.uniform(10, 30)  # Random solar for new phase
        self.current_wind_output = random.uniform(15, 25)   # Random wind for new phase
        # Change weather randomly
        self.current_weather = random.choice(list(WEATHER_TYPES.keys()))

        # Clear generation history for new phase
        self.generation_timeline.clear()
        self.frequency_history.clear()

        # Reset duck curve tracking for new phase
        self.duck_check_values = []
        self.duck_matches = []
        self.freq_jump_done = [False for _ in self.duck_check_times]
        self.matching_mode = [False for _ in self.duck_check_times]  # Reset for new phase

    def update_frequency(self, demand, generation, dt):
        # Calculate power imbalance (positive when generation > demand)
        imbalance = generation - demand

        # Update frequency based on imbalance
        # More generation = frequency increases, less generation = frequency decreases
        self.current_frequency += imbalance * FREQUENCY_CHANGE_RATE * dt / 100  # Scaled for reasonable changes

        # Add some damping to prevent wild oscillations
        self.current_frequency += (INITIAL_FREQUENCY - self.current_frequency) * 0.01 * dt

        # Store frequency history
        self.frequency_history.append(self.current_frequency)
        if len(self.frequency_history) > 100:
            self.frequency_history.pop(0)

        # Check if frequency is in warning range
        self.frequency_warning = not (FREQUENCY_RANGE[0] <= self.current_frequency <= FREQUENCY_RANGE[1])

    def check_phase_completion(self):
        if self.get_phase_time() >= PHASE_TIME:
            # only run once per phase end
            if self.phase_completed or self.game_over:
                return

            frequency_ok = FREQUENCY_RANGE[0] <= self.current_frequency <= FREQUENCY_RANGE[1]

            if frequency_ok:
                self.score += 1
                # mark phase completed and start animation timer
                self.phase_completed = True
                self.completion_animation_time = time.time()

                # if final phase, set win flags but DO NOT advance now
                if self.phase >= (PHASE_COUNT - 1):
                    self.game_won = True
                    self.game_over = True
            else:
                # immediate game over on failed phase end
                self.game_over = True
                self.completion_animation_time = time.time()

    def check_duck_curve_matching(self):
        tolerance = 5  # ±5 MW tolerance for matching

        # Get the duck curve values at check times
        self.duck_check_values = [
            get_duck_curve_value_at_time(self.phase, t) for t in self.duck_check_times
        ]

        # Check if generation matched at those times using timeline data
        self.duck_matches = []
        for i, check_time in enumerate(self.duck_check_times):
            # Find the generation value closest to the check time
            closest_generation = None
            for time_point, gen_value in self.generation_timeline:
                if abs(time_point - check_time) <= 0.5:  # Within 0.5 seconds of check time
                    closest_generation = gen_value
                    break

            if closest_generation is not None:
                duck_value = self.duck_check_values[i] if i < len(self.duck_check_values) else 0
                # Check if generation matches duck curve within tolerance
                if abs(closest_generation - duck_value) <= tolerance:
                    self.duck_matches.append(True)
                else:
                    self.duck_matches.append(False)
            else:
                self.duck_matches.append(False)  # No data point found

        # Calculate duck match score
        self.duck_match_score = sum(self.duck_matches)

    def add_generation_data(self, generation_value):
        """Add generation data point with current timestamp"""
        current_time = self.get_phase_time()
        self.generation_timeline.append((current_time, generation_value))

        # Limit timeline size to prevent memory issues
        if len(self.generation_timeline) > 1000:
            self.generation_timeline.pop(0)

        # Also add to old history for compatibility
        self.generation_history.append(generation_value)
        if len(self.generation_history) > 100:
            self.generation_history.pop(0)

    def freq_jump_at_checkpoints(self):
        """
        At each duck_check_time, if not already triggered for this checkpoint,
        check demand and generation at that point and jump frequency up or down by 1.0 Hz.
        After jump, if player matches the curve (generation matches duck curve within tolerance),
        frequency will gradually approach 50 Hz using the normal frequency update logic,
        but with a faster approach in matching mode.
        """
        tolerance = 5  # Increased from 1 to 5 MW
        current_time = self.get_phase_time()
        if not hasattr(self, "matching_mode"):
            self.matching_mode = [False for _ in self.duck_check_times]

        for idx, check_time in enumerate(self.duck_check_times):
            # Only trigger jump once per checkpoint
            if not self.freq_jump_done[idx] and abs(current_time - check_time) < 0.5:
                # Find the generation and demand at this checkpoint
                closest_gen = None
                if self.generation_timeline:  # Check if timeline has data
                    for t, gen in self.generation_timeline:
                        if abs(t - check_time) <= 0.5:
                            closest_gen = gen
                            break

                closest_demand = None
                if self.demand_history:  # Check if demand history has data
                    for i, d in enumerate(self.demand_history):
                        t = i * (PHASE_TIME / max(1, len(self.demand_history)))
                        if abs(t - check_time) <= 0.5:
                            closest_demand = d
                            break

                if closest_gen is None and self.generation_timeline:
                    closest_gen = self.generation_timeline[-1][1]
                if closest_demand is None and self.demand_history:
                    closest_demand = self.demand_history[-1]

                # Apply frequency jump only at checkpoint
                if closest_gen is not None and closest_demand is not None:
                    if closest_gen > closest_demand:
                        self.current_frequency += 1.0
                    elif closest_gen < closest_demand:
                        self.current_frequency -= 1.0

                self.freq_jump_done[idx] = True
                self.matching_mode[idx] = False  # Reset matching mode at jump

            # After jump, if player matches the curve, enable matching mode
            if self.freq_jump_done[idx] and idx < len(self.duck_check_times):
                # Find current generation and duck curve value at this checkpoint
                if self.generation_timeline:
                    current_gen = self.generation_timeline[-1][1]
                    duck_value = get_duck_curve_value_at_time(self.phase, check_time)
                    if abs(current_gen - duck_value) <= tolerance:
                        self.matching_mode[idx] = True
                    else:
                        self.matching_mode[idx] = False

        # If any matching_mode is active, frequency will approach 50 Hz faster
        if any(getattr(self, "matching_mode", [])):
            # Increase the factor for a faster approach (e.g., 0.2 instead of 0.05)
            self.current_frequency += (INITIAL_FREQUENCY - self.current_frequency) * 0.2

# Initialize game state
game_state = GameState()

# Particle system for visual effects
class Particle:
    def __init__(self, x, y, color, velocity, lifetime=2.0):
        self.x = x
        self.y = y
        self.color = color
        self.velocity = velocity
        self.lifetime = lifetime
        self.age = 0
        self.size = random.uniform(2, 6)

    def update(self, dt):
        self.x += self.velocity[0] * dt
        self.y += self.velocity[1] * dt
        self.age += dt
        return self.age < self.lifetime

    def draw(self, surface):
        if self.lifetime > 0:
            alpha = int(255 * max(0, 1 - self.age / self.lifetime))
            color = (*self.color[:3], alpha)
            size = int(self.size * max(0, 1 - self.age / self.lifetime))
            if size > 0:
                particle_surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                pygame.draw.circle(particle_surf, color, (size, size), size)
                surface.blit(particle_surf, (int(self.x - size), int(self.y - size)))

particles = []

def add_particles(x, y, color, count=5):
    for _ in range(count):
        velocity = (random.uniform(-50, 50), random.uniform(-100, -20))
        particles.append(Particle(x, y, color, velocity, random.uniform(1.0, 3.0)))

def draw_opening_screen(screen, dt):
    """Draw the opening screen/main menu"""
    # Animated background
    bg_gradient = create_gradient_surface(WIDTH, HEIGHT, DARK_BLUE, NAVY)
    screen.blit(bg_gradient, (0, 0))

    curve_colors = [NEON_CYAN, NEON_PINK, NEON_GREEN, NEON_YELLOW, PURPLE, CORAL, GOLD]
    curve_count = 7

    for curve_idx in range(curve_count):
    # Create curves at different vertical positions
        curve_y_offset = 300 + (curve_idx * 100)
        curve_amplitude = 40 + (curve_idx * 10)
        curve_frequency = 0.8 + (curve_idx * 0.2)
        time_offset = curve_idx * 2
    
    # Generate duck curve points
    points = []
    for i in range(200):
        x = (i / 199) * WIDTH
        # Create duck curve pattern with different parameters per curve
        t = (i / 199) * 24 + pulse_time * curve_frequency + time_offset
        duck_value = curve_amplitude * math.sin((t - 6) * math.pi / 6) + curve_amplitude * 0.7 * math.sin((t - 18) * math.pi / 4)
        y = curve_y_offset + duck_value * math.sin(pulse_time + curve_idx * 0.5)
        
        # Keep curves within screen bounds
        y = max(50, min(HEIGHT - 50, y))
        points.append((x, y))
    
    # Draw curve with glow effect and moving particles
    if len(points) > 1:
            curve_color = curve_colors[curve_idx % len(curve_colors)]
            alpha = int(80 + 40 * math.sin(pulse_time * 2 + curve_idx))
            
            # Glow effect
            for thickness in range(6, 0, -1):
                glow_alpha = max(0, 20 - (thickness * 3))
                glow_color = (*curve_color, glow_alpha)
                glow_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                pygame.draw.lines(glow_surf, glow_color, False, points, thickness)
                screen.blit(glow_surf, (0, 0))
    # [glow and particle animation code]
    # Main curve line
            pygame.draw.lines(screen, (*curve_color, alpha), False, points, 2)
            
            # Add moving particles along some curves
            if curve_idx % 2 == 0:  # Only on every other curve to avoid clutter
                particle_progress = (pulse_time * 0.3 + curve_idx * 0.1) % 1.0
                particle_index = int(particle_progress * len(points))
                if particle_index < len(points):
                    px, py = points[particle_index]
                    # Pulsing particle
                    particle_size = 3 + int(2 * math.sin(pulse_time * 4 + curve_idx))
                    pygame.draw.circle(screen, curve_color, (int(px), int(py)), particle_size)
                    pygame.draw.circle(screen, WHITE, (int(px), int(py)), particle_size, 1)

       # Main title with dramatic effect
    title_glow_size = int(8 + 5 * math.sin(pulse_time))
    for glow in range(title_glow_size, 0, -1):
        alpha = max(0, 25 - glow * 3)
        title_glow = pygame.font.Font(None, 100 + glow * 2).render("GRID COMMANDER", True, (*RED, alpha))
        title_rect = title_glow.get_rect(center=(WIDTH // 2, 150))
        screen.blit(title_glow, title_rect)

    title_text = pygame.font.Font(None, 120).render("GRID COMMANDER", True, GOLD)
    title_rect = title_text.get_rect(center=(WIDTH // 2, 150))
    screen.blit(title_text, title_rect)

    # Subtitle
    subtitle_alpha = int(200 + 55 * math.sin(pulse_time * 1.5))
    subtitle = large_font.render("EngX2025 - Frequency Mode", True, (*NEON_YELLOW, subtitle_alpha))
    subtitle_rect = subtitle.get_rect(center=(WIDTH // 2, 220))
    screen.blit(subtitle, subtitle_rect)

    # Mission briefing panel
    # Logo area on the right side
    logo_panel = pygame.Rect(WIDTH - 320, 280, 280, 320)
    draw_glass_panel(screen, logo_panel, NEON_GREEN, 15)
    
    # IEEE PES Logo placeholder (you'll need to load and display the actual image)
    # For now, we'll create a text representation
    logo_image = pygame.image.load("pes.JPG")
    logo_image = pygame.transform.scale(logo_image, (250, 200))  # Adjust size as needed
    screen.blit(logo_image, (logo_panel.left + 15, logo_panel.top + 60))    # Position logo elementsAdd a decorative globe/grid icon
    globe_center = (logo_panel.centerx, logo_panel.top + 170)
    globe_radius = 25
    

    # Mission briefing panel (adjusted size to accommodate logo)
    briefing_panel = pygame.Rect(WIDTH // 2 - 500, 300, 700, 300)
    draw_glass_panel(screen, briefing_panel, NEON_BLUE, 20)

    mission_title = large_font.render("MISSION BRIEFING", True, NEON_PINK)
    screen.blit(mission_title, (briefing_panel.centerx - mission_title.get_width() // 2, briefing_panel.top + 20))
        # Mission text
    mission_lines = [
        "Welcome to Grid Commander! You are in charge of a power grid.",
        "",
        "OBJECTIVES:",
        "• Balance electricity supply and demand across 5 phases",
        "• Maintain grid frequency between 49.8-50.2 Hz",
        "• Control hydro and thermal power plants",
        "• Adapt to weather changes affecting renewable energy",
        "• Complete checkpoints by matching demand curves",
        "",
        "Grid stability depends on your decisions. Good luck, Commander!"
    ]

    y_offset = briefing_panel.top + 70
    for line in mission_lines:
        if line == "":
            y_offset += 15
            continue
        elif line.startswith("OBJECTIVES:"):
            text_color = NEON_GREEN
            text_font = font
        elif line.startswith("•"):
            text_color = WHITE
            text_font = small_font
        else:
            text_color = LIGHT_GRAY
            text_font = small_font if len(line) > 50 else font

        mission_text = text_font.render(line, True, text_color)
        screen.blit(mission_text, (briefing_panel.left + 40, y_offset))
        y_offset += 25

# Create menu buttons
start_button = MenuButton(WIDTH // 2 - 150, HEIGHT - 250, 300, 60, "START GAME", DARK_BLUE, NEON_BLUE)
quit_button = MenuButton(WIDTH // 2 - 150, HEIGHT - 170, 300, 60, "QUIT", DARK_RED, RED)

def draw_phase_info(screen, game_state):
    """Draw phase and time information at top right"""
    # Phase info
    phase_text = large_font.render(f"PHASE {game_state.phase + 1}/5", True, NEON_CYAN)
    phase_rect = phase_text.get_rect()
    phase_rect.topright = (WIDTH - 30, 20)  # 30px padding from right

    # Background panel for phase
    phase_panel = pygame.Rect(WIDTH - 200, 10, 180, 50)
    draw_glass_panel(screen, phase_panel, NEON_BLUE, 20)
    screen.blit(phase_text, phase_rect)

    # Time info (5mm = ~19 pixels below phase)
    remaining_time = max(0, PHASE_TIME - game_state.get_phase_time())
    time_text = large_font.render(f"TIME: {int(remaining_time)}s", True, NEON_GREEN)
    time_rect = time_text.get_rect()
    time_rect.topright = (WIDTH - 30, 90)  # 19px gap + panel height

    # Background panel for time
    time_panel = pygame.Rect(WIDTH - 200, 80, 180, 50)
    draw_glass_panel(screen, time_panel, NEON_GREEN, 20)
    screen.blit(time_text, time_rect)

# Main game loop
while game_state.running:
    dt = clock.tick(FPS) / 1000.0
    pulse_time += dt
    glow_intensity = (math.sin(pulse_time * 3) + 1) * 0.5
    mouse_pos = pygame.mouse.get_pos()

    # Handle Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_state.running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if game_state.current_state == GAME_STATE_PLAYING:
                    game_state.current_state = GAME_STATE_MENU
                else:
                    game_state.running = False
            elif event.key == pygame.K_r and game_state.game_over:
                # Restart game
                game_state.start_game()
                particles.clear()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if game_state.current_state == GAME_STATE_MENU:
                if start_button.is_clicked(mouse_pos, True):
                    game_state.start_game()
                    particles.clear()
                elif quit_button.is_clicked(mouse_pos, True):
                    game_state.running = False

        # Handle slider events only during gameplay
        if game_state.current_state == GAME_STATE_PLAYING and not game_state.game_over:
            for slider in hydro_sliders + thermal_sliders:
                slider.handle_event(event)

    # Update menu buttons
    if game_state.current_state == GAME_STATE_MENU:
        start_button.update(mouse_pos, dt)
        quit_button.update(mouse_pos, dt)

    # Update particles
    particles = [p for p in particles if p.update(dt)]
    # Limit particle count for performance
    if len(particles) > 500:
        particles = particles[-500:]

    # Game state specific updates and rendering
    if game_state.current_state == GAME_STATE_MENU:
        # Draw opening screen
        draw_opening_screen(screen, dt)

        # Draw menu buttons
        start_button.draw(screen, large_font)
        quit_button.draw(screen, large_font)

        # Draw particles if any
        for particle in particles:
            particle.draw(screen)

    elif game_state.current_state == GAME_STATE_PLAYING:
        # Handle game over state first
        if game_state.game_over:
            game_state.current_state = GAME_STATE_GAME_OVER

        # Update generation values from sliders
        if not game_state.paused and not game_state.game_over:
            for slider in hydro_sliders + thermal_sliders:
                slider.update(dt)

            # Calculate current time of day (0-24 hours) for duck curve
            phase_seconds = min(game_state.get_phase_time(), PHASE_TIME)
            phase_progress = phase_seconds / PHASE_TIME
            current_hour = 6 + phase_progress * 24  # Start at 6 AM, progress through day

            # Get current demand from duck curve pattern using per-phase clamped function
            current_demand = get_duck_curve_value_at_time(game_state.phase, phase_seconds)

            # Apply weather effects to generation
            weather = WEATHER_TYPES[game_state.current_weather]

            # Calculate actual generation with weather effects
            hydro_generation = sum(plant["current"] * weather["hydro_multiplier"]
                                  for plant in power_plants["hydro"].values())

            thermal_generation = sum(plant["current"] for plant in power_plants["thermal"].values())

            # Update renewable energy every 10 seconds
            if game_state.get_phase_time() - game_state.renewable_update_time >= 10:
                game_state.renewable_update_time = game_state.get_phase_time()

                # Solar generation (depends on time of day and weather)
                solar_hour = current_hour % 24
                if 6 < solar_hour < 18:
                    base_solar = 50 * math.sin((solar_hour - 6) * math.pi / 12)
                    # Random variation ±20%
                    game_state.current_solar_output = base_solar * random.uniform(0.8, 1.2) * weather["solar_multiplier"]
                else:
                    game_state.current_solar_output = 0

                # Wind generation with random variation
                base_wind = 25
                # Random variation ±40%
                game_state.current_wind_output = base_wind * random.uniform(0.6, 1.4)

            # Apply the current renewable values
            power_plants["renewables"]["solar"]["current"] = game_state.current_solar_output
            power_plants["renewables"]["wind"]["current"] = game_state.current_wind_output

            total_generation = hydro_generation + thermal_generation + game_state.current_solar_output + game_state.current_wind_output

            # Update frequency based on supply-demand balance
            game_state.update_frequency(current_demand, total_generation, dt)

            # Store history for phase completion check
            game_state.demand_history.append(current_demand)
            # NEW: Add generation data with timestamp
            game_state.add_generation_data(total_generation)

            if len(game_state.demand_history) > 100:
                game_state.demand_history.pop(0)

            # Frequency jump at checkpoints based on demand/generation
            game_state.freq_jump_at_checkpoints()

            # Check if phase is completed
            game_state.check_phase_completion()

        # Draw game screen
        draw_game_screen(screen, game_state, dt)

    elif game_state.current_state == GAME_STATE_GAME_OVER:
        # Draw game over screen
        draw_game_over_screen(screen, game_state, dt)

    # Flip display to show all drawn elements (runs every frame)
    pygame.display.flip()

    # Check if total game time is up (runs every frame)
    if game_state.current_state == GAME_STATE_PLAYING and game_state.get_elapsed_time() >= TOTAL_GAME_TIME and not game_state.game_over:
        game_state.game_over = True

# End of main loop
pygame.quit()
