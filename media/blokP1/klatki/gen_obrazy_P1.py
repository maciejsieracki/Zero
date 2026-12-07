#!/usr/bin/env python3
"""Obrazy wzorcowe sceny 5 (dawny blok P1), Seedream 5.5 (edycja z obrazami wejsciowymi). ECHO-127.
Uzycie (z katalogu media/blokP1): ARK_API_KEY=proxy-injected python3 klatki/gen_obrazy_P1.py ID [ID...]
Kazdy obraz: <out>.jpg + <out>.meta.json (prompt, wejscia, usage)."""
import base64, json, os, sys, urllib.request, urllib.error
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
P, M = '../referencje/postacie/', '../referencje/miejsca/'
ANIME = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background, same style '
         'as the input images. Flashback colour: slightly warm, gently faded. No text, letters, numbers or logos anywhere. ')
VERA = ('Vera (24, the same young woman as in the Vera input image, same face): long straight light blonde hair worn loose, '
        'olive-grey knitted sweater, dark trousers, flat dark shoes, and a LARGE dark navy hiking-style backpack worn on BOTH '
        'shoulders (both straps visible over her shoulders). ')
DAB = ('Dabrowski (30, the same man as in his input image, same face): short tousled dark brown hair, a few days of stubble, '
       'an oversized brown sweatshirt, dark trousers. ')
ROOMFREE = ('The office floor has a clear free path: there are NO book stacks or papers on the floor between the door and the '
            'desk, along the bookshelves to the end of the desk, and around both chairs; the remaining book stacks stand only '
            'against the walls and under the blackboard. ')
J = {
 'VERA_P1_24_plecak': (['referencje/'], [P + 'VERA_P1_24_glowny.jpg', P + 'VERA_P1_24_tyl.jpg'], '960x1708',
   'Character reference sheet on a plain light grey background, full body, standing, three-quarter view facing RIGHT. ' + VERA +
   'She holds an unfolded paper campus map with BOTH hands in front of her chest (the map shows only coloured shapes and lines, no '
   'letters). EXACTLY ONE person. ' + ANIME),
 'M04_gabinet_wolna_droga': (['referencje/'], [M + 'M04_UW_GABINET_DABROWSKIEGO_glowny.jpg'], '1708x960',
   'Edit the image: keep EXACTLY the same office, camera, framing, light, window, blackboard, bookshelves, desk, green desk chair '
   'behind the desk and wooden guest chair in front of the desk. Only change: ' + ROOMFREE + 'Nobody in the room. ' + ANIME),
 'M04_gabinet_wolna_droga_v2': (['referencje/'], ['referencje/M04_gabinet_wolna_droga.jpg', 'referencje/M04_gabinet_z_boku.jpg'], '1708x960',
   'Edit the FIRST image: keep EXACTLY the same office, camera, framing, light, window, blackboard, bookshelves, guest chair, '
   'desk and the free floor. Only change: the green desk chair must stand BETWEEN the desk and the WINDOW, centred behind the '
   'middle of the desk, directly in front of the window, with its back to the window and its seat facing the desk and the '
   'camera - exactly like in the second image, where the green chair stands between the desk and the window. Behind the green '
   'chair there is ONLY the window, NOT the bookshelves. Nobody in the room. ' + ANIME),
 'M04_gabinet_wolna_droga_v3': (['referencje/'], ['referencje/M04_gabinet_wolna_droga.jpg', 'referencje/M04_gabinet_z_boku.jpg'], '1708x960',
   'Edit the FIRST image: keep the same office, camera position, light, blackboard on the left wall, bookshelves on the right '
   'wall, the window on the far wall and the wooden guest chair. MOVE THE DESK AND THE GREEN CHAIR TO THE LEFT so that the desk '
   'stands centred directly IN FRONT OF THE WINDOW, parallel to the window wall, and the green desk chair stands between the '
   'desk and the window, exactly in the middle of the window, its back to the window. Seen from the camera, the green chair is '
   'framed by the window glass on both sides; NO bookshelf is behind or next to the green chair - the bookshelves begin clearly '
   'to the RIGHT of the window, beyond the end of the desk. The wooden guest chair stands in front of the desk on the left, on '
   'the camera side. Free floor between the camera and the desk. Nobody in the room. ' + ANIME),
 'M04_gabinet_K1_od_drzwi_v4': (['referencje/'], ['referencje/M04_gabinet_K1_od_drzwi.jpg', 'referencje/M04_gabinet_z_boku.jpg'], '1708x960',
   'Edit the FIRST image: keep the same office, camera position, light, window, blackboard on the left wall, bookshelves on the '
   'right wall, lamp, mug and papers. ONLY CHANGE: MOVE THE DESK FORWARD, TOWARDS THE CAMERA, about 1.5 metres away from the '
   'window wall, as in the second image. Between the back edge of the desk and the window there is now a wide free strip of '
   'floor with ENOUGH ROOM FOR A MAN TO SIT: the green swivel desk chair stands in that strip, behind the desk, in the middle '
   'of the window, its back to the window, not touching the window sill. The green chair is still framed by the window glass, '
   'NO bookshelf behind it. THE ROOM IS LARGER AND WIDER than in the first image, like in the second image: about 1.5 metres of '
   'free floor between the LEFT end of the desk and the blackboard wall, and about 1.5 metres between the RIGHT end of the desk '
   'and the bookshelves; the camera sees more of the side walls and the floor. The wooden guest chair stands right AT the front '
   'of the desk on the left, on the camera side. Free floor between the camera and the desk. Nobody in the room. ' + ANIME),
 'M04_gabinet_K1_od_drzwi_v5': (['referencje/'], ['referencje/M04_gabinet_K1_od_drzwi_v4.jpg', 'referencje/M04_gabinet_z_boku.jpg'], '1708x960',
   'Draw a NEW wide shot of the SAME professor office as in the input images (same furniture, colours, light and style), but '
   'the ROOM IS BIGGER: about 5 metres wide and 6 metres deep. Camera in the doorway on the near wall, chest height, wide lens, '
   'static, looking straight at the window wall. The window is in the middle of the far wall. The blackboard hangs on the LEFT '
   'side wall, the tall bookshelves stand along the RIGHT side wall and begin only to the right of the window. The desk stands '
   'centred in front of the window, parallel to it, about 1.5 metres away from the window wall; behind it, between the desk and '
   'the window, the green swivel chair with plenty of room for a man to sit, its back to the window, framed by the window glass. '
   'WIDE free floor on BOTH sides of the desk: about 1.5 metres between the left end of the desk and the blackboard wall and '
   'about 1.5 metres between the right end of the desk and the bookshelves. The small wooden guest chair is PULLED IN TO THE '
   'DESK: it stands directly at the FRONT edge of the desk, slightly left of the desk centre, its seat partly under the desk '
   'top, facing the desk and the green chair, its back towards the camera - a visitor chair placed for a conversation across '
   'the desk, NOT standing aside. Free floor between the camera and the desk. The open door leaf at the right edge of the '
   'frame. Nobody in the room. ' + ANIME),
 'UJ3-06-07_koniec': (['klatki/'], ['klatki/UJ3-06-07_start.jpg', P + 'DABROWSKI_P1_30_glowny.jpg', 'referencje/M04_gabinet_K1_od_drzwi.jpg'], '1708x960',
   'Edit the FIRST image: keep EXACTLY the same camera, framing, corridor wall, door frame, light and colours. Change: the wooden '
   'door is now OPEN, swung INTO the office on its hinges on the RIGHT side of the door frame: the door leaf is seen INSIDE the '
   'room, at a steep angle, behind the doorway on the right, its inner side and its handle facing the doorway. There is only '
   'ONE door leaf and only ONE handle. Through the open doorway we see the office of the third image (window, bookshelves) out '
   'of focus. ' + DAB + 'He stands IN the doorway facing the camera, seen from the waist up, eyebrows slightly raised; his '
   'RIGHT hand rests on the inner handle of the open door leaf (on the right), his LEFT hand holds a white coffee mug at chest '
   'height. EXACTLY ONE person. Nobody in the corridor. ' + ANIME),
 'UJ3-06-07_koniec_v2': (['klatki/'], ['klatki/UJ3-06-07_start.jpg', P + 'DABROWSKI_P1_30_glowny.jpg', 'referencje/M04_gabinet_K1_od_drzwi.jpg'], '1708x960',
   'Edit the FIRST image: keep EXACTLY the same camera, framing, corridor wall and the SAME door frame with EXACTLY the same '
   'width and position. Change: the single wooden door (hinges on its RIGHT edge) is now OPEN INTO the office at about 85 '
   'degrees: the leaf is seen almost EDGE-ON as a NARROW dark-wood strip just inside the room behind the RIGHT side of the '
   'door frame, close to the inner wall. NO wide door panel inside the doorway, NO second door, NO second leaf, NO second '
   'handle, NO second door frame anywhere; the doorway is NOT wider than in the first image. Through the open doorway: the '
   'office of the third image out of focus (window straight ahead, bookshelves on the right). ' + DAB + 'He stands in the '
   'middle of the doorway facing the camera, seen from the waist up, eyebrows slightly raised, a white coffee mug in his '
   'LEFT hand at chest height, his RIGHT arm relaxed down. EXACTLY ONE person. Nobody in the corridor. ' + ANIME),
 'UJ3-08_start': (['klatki/'], ['klatki/UJ3-06-07_koniec_v4.jpg', 'referencje/VERA_P1_24_plecak.jpg', P + 'DABROWSKI_P1_30_3_4_lewo.jpg', M + 'M03_UW_KORYTARZ_WYDZIALU_widok_E.jpg'], '1708x960',
   'The same office door as in the first image, now seen from the side. GEOMETRY (very important): the camera stands in the '
   'corridor about 3 m to the side of the door, on the HANDLE side of the door, at chest height, looking ALONG the corridor '
   'towards the hinge side; static. The door wall runs along the RIGHT side of the frame and recedes into the depth; the '
   'corridor windows with daylight are on the LEFT behind Vera. The doorway is ONE narrow single door frame (about 90 cm), '
   'seen at an angle on the right. The door is hinged on the FAR jamb of the doorway (the jamb farther from the camera) and '
   'is OPEN INTO THE OFFICE at 90 degrees: the single leaf stands INSIDE the room, perpendicular to the door wall, attached to '
   'the far jamb; we look at its INNER FACE through the doorway - a dark wooden panel standing behind Dabrowski on the far '
   'side of the opening, with ONE lever handle near its free edge deep inside the room. Between the near jamb and the leaf a '
   'strip of the bright office (bookshelf, window light) is visible. FORBIDDEN: NO door leaf in the corridor, NO second door, '
   'NO second leaf, NO second door frame, NO cork board, NO notice board; around the door frame only a plain painted wall. '
   + DAB + 'He stands ON the threshold inside the door frame, facing LEFT towards Vera (his LEFT side towards the camera), a '
   'white coffee mug in his LEFT hand at chest height, his RIGHT arm relaxed down, not touching the door. Vera (second image: '
   'tall slim young woman, long straight platinum-blonde hair, grey-olive sweater, dark trousers, a LARGE dark backpack on BOTH '
   'shoulders) stands in the corridor in the LEFT half of the frame, about 1.2 m in front of him, facing RIGHT, upright, a '
   'folded paper map in her lowered LEFT hand. Both seen from the knees up, nobody close to the camera. EXACTLY TWO people. ' + ANIME),
 'M04_gabinet_z_boku': (['referencje/'], ['referencje/M04_gabinet_wolna_droga.jpg', M + 'M04_UW_GABINET_DABROWSKIEGO_widok_W.jpg'], '1708x960',
   'The SAME office as in the input images, a new camera position: the camera stands at the bookshelf wall and looks across the '
   'room towards the blackboard wall, at chest height, static. The wooden desk stands in the middle of the frame seen from its '
   'END (side view): the window side of the desk on the RIGHT, the door side on the LEFT. Behind the desk on the RIGHT side the '
   'green desk chair, pushed in; in front of the desk on the LEFT side the wooden guest chair, pushed in. On the desk: messy '
   'papers and folders. The blackboard with chalk diagrams (no readable letters) on the back wall, part of the window at the '
   'RIGHT edge. ' + ROOMFREE + 'Nobody in the room. ' + ANIME),
 'UJ3-10_start': (['klatki/'], ['referencje/M04_gabinet_z_boku.jpg', 'referencje/VERA_P1_24_plecak.jpg', P + 'DABROWSKI_P1_30_3_4_lewo.jpg'], '1708x960',
   'Edit the FIRST image: keep EXACTLY that office, camera, framing, light and furniture (door on the LEFT wall, blackboard on '
   'the back wall, desk in the middle seen from its end, wooden guest chair on the LEFT side of the desk, green desk chair on the '
   'RIGHT side of the desk, window at the RIGHT edge). Changes: the door on the LEFT is OPEN inwards into the room. ' + VERA +
   'She stands IN the open doorway on the left, facing into the room, a folded paper map in her LEFT hand. ' + DAB + 'He stands '
   'one step inside the room near the door, on the free floor between the door and the desk, turned towards the desk, holding '
   'a white coffee mug in his RIGHT hand at chest height. Nothing else changes. EXACTLY TWO people, each once, feet on the floor. ' + ANIME),
 'UJ3-10_koniec': (['klatki/'], ['klatki/UJ3-10_start.jpg'], '1708x960',
   'Edit the image: keep EXACTLY the same office, camera, framing, light and furniture. Changes: the door on the LEFT is now fully '
   'CLOSED. Vera (same woman, same backpack on both shoulders, folded map in her LEFT hand) stands on the free floor next to the '
   'wooden guest chair on the LEFT side of the desk, facing RIGHT, looking around with a small smile. Dabrowski (same man) stands '
   'on the RIGHT side of the desk next to the green desk chair (between the desk and the window), facing LEFT; the white coffee '
   'mug stands on the desk corner nearest the window; his hands are empty. Nobody at the door. EXACTLY TWO people, each once, '
   'feet on the floor, nobody inside or on the furniture. ' + ANIME),
 'UJ3-19_start': (['klatki/'], ['referencje/M04_gabinet_z_boku.jpg', 'referencje/VERA_P1_24_plecak.jpg', P + 'DABROWSKI_P1_30_3_4_lewo.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY that office, camera, framing, light and furniture. Add two people. ' + VERA + 'She stands '
   'on the LEFT, in front of the desk next to the wooden guest chair (the chair is still pushed in), facing RIGHT, a folded paper '
   'map in her LEFT hand. ' + DAB + 'He SITS on the green desk chair BEHIND the desk on the RIGHT, facing LEFT towards her, '
   'forearms on the desk; a white coffee mug on the desk corner nearest the window. EXACTLY TWO people, each once; Vera\'s feet '
   'on the floor in front of the desk. ' + ANIME),
 'UJ3-19_koniec': (['klatki/'], ['klatki/UJ3-19_start.jpg'], '1708x960',
   'Edit the image: keep EXACTLY the same office, camera, framing, light, furniture and Dabrowski sitting behind the desk. '
   'Changes for Vera only: she now SITS on the wooden guest chair, pulled out a little from the desk, facing RIGHT towards '
   'Dabrowski; she no longer wears the backpack - the dark navy backpack stands on the floor to the LEFT of her chair with the '
   'folded map lying on top of it; a closed notebook lies on the desk in front of her. EXACTLY TWO people, each once. ' + ANIME),
    # ECHO-140: UJ3-16 - mapa zlozona w LEWEJ rece opuszczonej w dol (jak w UJ3-18), Vera patrzy na Dabrowskiego
    'UJ3-16_start_v3': (['klatki/'], ['klatki/UJ3-16_start_v2.jpg', 'klatki/UJ3-18_start_v4.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY that office, camera, framing, light, furniture, the wooden armchair with armrests, '
   'Dabrowski sitting behind the desk, and Vera standing on the LEFT with the backpack on her shoulders. ONE change only: '
   'Vera no longer holds the map up in front of her and does not look at it. The map is FOLDED and she holds it in her LEFT '
   'hand, her left arm hanging relaxed DOWN along her body, the folded map at the height of her thigh (like in the second '
   'image); her right arm also hangs relaxed down. She looks at Dabrowski, her head turned RIGHT towards him. EXACTLY TWO '
   'people, each once. ' + ANIME),
    'UJ3-16_start_v4': (['klatki/'], ['klatki/UJ3-16_start_v3.jpg'], '1708x960',
   'Edit the image: keep EXACTLY everything - office, camera, framing, light, furniture, Dabrowski, Vera\'s pose, face, '
   'backpack and clothes. ONE change only - which hand holds the map. Vera faces RIGHT, so her RIGHT arm is the arm NEAREST to '
   'the camera and her LEFT arm is on the FAR side of her body. Her near (RIGHT) hand must now be EMPTY, hanging relaxed down '
   'along her thigh. The folded map is held in her FAR (LEFT) hand, the left arm also hanging down, the folded map partly '
   'visible just in front of her far thigh, partly hidden behind her body. Only ONE map. EXACTLY TWO people, each once. ' + ANIME),
    # ECHO-142: drzwi na korytarzu = drzwi z matowa szybka (jak od srodka), bez tablicy korkowej i naklejek, klamka po prawej
    'UJ3-05_start_v2': (['klatki/'], ['klatki/UJ3-05_klatka0_stara.jpg', 'klatki/UJ3-06-07_start_v2.jpg', 'klatki/UJ3-19_start_v2.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY that corridor, camera, framing, light, ceiling lamps, floor and the FOUR doors in the '
   'same places; nobody in the corridor. ' + 'Every office door in the corridor is the SAME simple single wooden door: dark brown wood, ONE small rectangular FROSTED GLASS window in the UPPER part of the leaf (like the office door seen from inside in the third image), hinges on the LEFT edge, a dark metal lever handle on the RIGHT edge at hip height. NO cork board, NO notice board, NO papers, NO stickers, NO signs, NO name plates on any door or on the wall next to the doors. ' + 'The second image shows the wood colour and the handle; the third image '
   'shows the frosted glass window as seen from inside. EXACTLY ZERO people. ' + ANIME),
    'UJ3-05_koniec_v2': (['klatki/'], ['klatki/UJ3-05_start_v2.jpg', 'klatki/UJ3-05_koniec_stary.jpg', 'referencje/VERA_P1_24_plecak.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY that corridor, camera, framing, light and the FOUR identical doors with frosted glass '
   'windows, handles on the RIGHT, no boards, no papers, no stickers. Add ONE person: Vera, dressed exactly as in the second '
   'and third image (long light blonde hair, olive-grey sweater, dark trousers, flat dark shoes, LARGE dark navy backpack on '
   'both shoulders). She stands with her BACK to the camera directly in front of the LAST door on the RIGHT (the fourth '
   'door), close to it, her feet on the floor; she has just knocked: her RIGHT hand is lowered, her LEFT hand holds the '
   'FOLDED paper map hanging down at her thigh. The door is closed. EXACTLY ONE person. ' + ANIME),
    'UJ3-06-07_start_v3': (['klatki/'], ['klatki/UJ3-06-07_start_v2.jpg', 'klatki/UJ3-05_start_v2.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY everything - camera, framing, wall, light, door frame, the closed wooden door leaf, '
   'its hinges on the LEFT and the lever handle on the RIGHT. ONE change only: add ONE small rectangular FROSTED GLASS '
   'window in the UPPER part of the door leaf, the same as on the doors in the second image (matte, translucent, light '
   'grey, no text, nothing visible through it). No board, no papers, no stickers. ' + ANIME),
    'UJ3-01_start_v2': (['klatki/'], ['klatki/UJ3-01_klatka0_stara.jpg', 'klatki/UJ3-05_start_v2.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY that corridor, camera, perspective, windows, radiators, ceiling lamps, floor, light '
   'and the doors in the same places; nobody in the corridor. Change ONLY the office doors on the RIGHT wall: each must be '
   'the same plain dark brown wooden door as in the second image, with ONE small FROSTED GLASS window in the UPPER part. '
   'On every door on the right wall the lever handle is on the edge NEAREST to the camera (the right edge of the door as '
   'seen in this picture) and the hinges on the far edge. REMOVE the cork board and ALL papers, stickers, signs and name '
   'plates. The door at the far end of the corridor stays as it is. EXACTLY ZERO people. ' + ANIME),
    'UJ3-04_start_v3': (['klatki/'], ['klatki/UJ3-04_start_v2.jpg', 'klatki/UJ3-05_start_v2.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY everything - Vera, her face, hair, sweater, backpack, the unfolded map, the camera, '
   'framing, light, and the doors with frosted glass windows behind her. ONE change only: on EVERY door in the background '
   'the lever handle must be on the RIGHT edge of the door (as in the second image), not on the left; hinges on the left '
   'edge. No boards, no papers, no stickers. EXACTLY ONE person. ' + ANIME),
    'UJ3-01_start_v3': (['klatki/'], ['klatki/odrzucone/UJ3-01_start_v2.jpg'], '1708x960',
   'Edit the image: keep EXACTLY everything - corridor, perspective, windows, lamps, floor, light, the doors with frosted '
   'glass windows. ONE change only - the side of the handles and hinges on the doors of the RIGHT wall. On EVERY door of '
   'the right wall MOVE the lever handle to the vertical edge of the door that is CLOSER to the camera (on the big nearest '
   'door: its RIGHT edge in this picture, next to the bottom-right corner of the frame) and put the hinges on the edge that '
   'is FARTHER from the camera (towards the end of the corridor). No other change. EXACTLY ZERO people. ' + ANIME),
    'UJ3-04_start_v4': (['klatki/'], ['klatki/odrzucone/UJ3-04_start_v3.jpg'], '1708x960',
   'Edit the image: keep EXACTLY everything - Vera, face, hair, sweater, backpack, map, camera, framing, light, the doors '
   'with frosted glass windows behind her. ONE change only: on the narrow door in the middle of the background, MOVE the '
   'lever handle from its LEFT edge to its RIGHT edge, at the same height; every door in the picture has the handle on its '
   'RIGHT edge. No other change. EXACTLY ONE person. ' + ANIME),
    'UJ3-05_koniec_v3': (['klatki/'], ['klatki/UJ3-05_koniec_v2.jpg', 'klatki/UJ3-05_start_v2.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY everything - corridor, camera, framing, light, the four doors, Vera, her pose, '
   'backpack and the folded map in her left hand. ONE change only: on the door Vera stands in front of (the fourth, '
   'rightmost door) the lever handle must be on the RIGHT edge of the door, exactly like on the same door in the second '
   'image, and NOT on the left edge; remove the handle from the left edge. Vera\'s RIGHT hand is raised at face height '
   'with the knuckles towards the door, as if knocking, in the middle of the door - not on the handle. EXACTLY ONE person. ' + ANIME),
    'UJ3-06-07_koniec_v5': (['klatki/'], ['klatki/UJ3-06-07_koniec_v4.jpg', 'klatki/UJ3-06-07_start_v3.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY everything - camera, framing, corridor wall, door frame, the open door leaf seen '
   'almost edge-on on the LEFT inside the room, Dabrowski, his face, sweatshirt, the white mug, the office behind him, the '
   'light. ONE change only: the handle on the open door leaf is a dark metal LEVER handle - a straight horizontal bar '
   'with a small rectangular back plate, exactly the same lever as on the closed door in the second image - and NOT a '
   'round knob. Seen from this angle the lever sticks out of the leaf as a short horizontal bar. EXACTLY ONE person. ' + ANIME),
    'UJ3-04_start_v2': (['klatki/'], ['klatki/UJ3-04_klatka0_stara.jpg', 'klatki/UJ3-05_start_v2.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY Vera, her face, hair, sweater, backpack, the unfolded map in her hands, the camera, '
   'framing and light. Change ONLY the doors in the background behind her: they must look like the doors in the second '
   'image - plain dark brown wooden doors, each with ONE small frosted glass window in the upper part and the lever handle '
   'on the RIGHT edge. REMOVE the cork board and all papers and stickers from the door. EXACTLY ONE person. ' + ANIME),
    # ECHO-139: krzeslo goscia = drewniany fotelik Z PODLOKIETNIKAMI jak w UJ3-18
    'UJ3-19_start_v2': (['klatki/'], ['klatki/UJ3-19_start.jpg', 'klatki/UJ3-18_start_v4.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY that office, camera, framing, light, desk, Dabrowski sitting behind the desk and Vera '
   'standing with the backpack and the map. ONE change only: replace the wooden guest chair next to Vera with the SAME wooden '
   'armchair as in the second image - a small wooden chair with a slatted back and TWO wooden ARMRESTS (one on each side), the '
   'same colour and shape; it stands at the same place on the LEFT front side of the desk, pushed in close to the desk, empty. '
   'Both armrests clearly visible. EXACTLY TWO people, each once. ' + ANIME),
    'UJ3-19_koniec_v2': (['klatki/'], ['klatki/UJ3-19_koniec.jpg', 'klatki/UJ3-19_start_v2.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY that office, camera, framing, light, desk, Dabrowski sitting behind the desk, the backpack '
   'on the floor with the folded map on top and the notebook on the desk. ONE change only: Vera\'s chair must be the SAME wooden '
   'armchair as in the second image - wooden slatted back and TWO wooden ARMRESTS. The armchair is pulled out a little from the '
   'desk; Vera SITS IN it, BETWEEN the two armrests, her hips on the seat, the left armrest at her left side and the right '
   'armrest at her right side, both armrests clearly visible and whole, nothing passes through them; she faces RIGHT towards '
   'Dabrowski. EXACTLY TWO people, each once. ' + ANIME),
    'UJ3-06-07_koniec_v4': (['klatki/'], ['klatki/UJ3-06-07_koniec_v3.jpg', P + 'DABROWSKI_P1_30_glowny.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY everything - camera, framing, corridor wall, the SAME door frame, the open door leaf '
   'seen edge-on at the LEFT side of the doorway, the office behind, the light, the man, his face and pose. The ONLY change: '
   'the white coffee mug is now in his LEFT hand (the hand on the RIGHT side of the picture) at chest height, and his RIGHT '
   'arm (on the LEFT side of the picture) hangs relaxed down, empty hand. NO second door, NO second leaf. EXACTLY ONE person. ' + ANIME),
 'UJ3-09_start_v2': (['klatki/'], ['klatki/UJ3-09_start.jpg'], '1708x960',
   'Edit the image: keep EXACTLY the same close shot, camera, framing, man, face, office background and light. Changes: (1) '
   'REMOVE the door leaf and the door handles at the RIGHT edge of the picture - there is NO door leaf, NO handle anywhere '
   'in the frame; at the right edge only the bookshelf and the plain wall. (2) The white coffee mug is in his LEFT hand (the '
   'hand on the RIGHT side of the picture), at lower chest height. EXACTLY ONE person. ' + ANIME),
    'UJ3-08_start_v2': (['klatki/'], ['klatki/odrzucone/UJ3-08_start_v1_skrzydlo_w_druga_strone.jpg', 'klatki/UJ3-06-07_koniec_v4.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY the same corridor, camera, framing, light, Vera (backpack, map) and Dabrowski (pose, '
   'mug in his LEFT hand). The ONLY change is the door: the hinges must be on the LEFT jamb of the doorway (the jamb nearer '
   'to Vera), exactly like in the second image. The single door leaf stands OPEN INTO THE OFFICE at about 90 degrees, '
   'INSIDE the room behind the LEFT jamb, seen almost edge-on as a narrow dark-wood strip just behind the left side of the '
   'door frame. The RIGHT jamb and the right part of the doorway are FREE: NO door leaf, NO handle on the right side; '
   'through the doorway the office with bookshelves and window light. NO second door, NO second leaf, NO cork board. The '
   'door frame keeps the same width and position. EXACTLY TWO people. ' + ANIME),
 'UJ3-02_start_v2': (['klatki/'], ['klatki/odrzucone/UJ3-02_start_v1_podwojne_drzwi.jpg'], '1708x960',
   'Edit the image: keep EXACTLY the same corridor, camera, framing, light, windows, radiator and Vera with the map. The ONLY '
   'change: the DOUBLE door on the RIGHT side of the back wall becomes ONE SINGLE wooden door identical to the door on the '
   'left (one leaf, one door frame, one handle), and the cork notice board is REMOVED - only plain painted wall there. All '
   'doors in the corridor are SINGLE doors. ' + ANIME),
    'UJ3-08_start_v3': (['klatki/'], ['klatki/odrzucone/UJ3-08_start_v2_za_szerokie.jpg', 'klatki/UJ3-06-07_koniec_v4.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY the same corridor, camera, light, Vera (backpack, map, pose) and Dabrowski (pose, face, '
   'mug in his LEFT hand). The ONLY change: the office doorway is MUCH NARROWER - a normal single-door frame about 90 cm '
   'wide, the same proportions as the door in the second image: the inner opening is only about 1.5 times as wide as '
   'Dabrowski\'s shoulders and about 2.3 times taller than wide. The RIGHT jamb moves to the left, close to Dabrowski\'s '
   'side; to the right of the door frame there is only plain painted corridor wall. The LEFT jamb keeps the hinges and the '
   'single leaf stays OPEN INTO THE OFFICE, inside the room behind the left jamb, seen edge-on as a narrow strip. Through '
   'the narrow doorway only a narrow view of the office (window light, a green desk chair). It must NOT look like a double '
   'door: NO second leaf, NO wide opening, NO cork board. EXACTLY TWO people. ' + ANIME),
    'UJ3-18_start_v3': (['klatki/'], ['klatki/odrzucone/UJ3-18_start_v2_drzwi_z_prawej.jpg'], '1708x960',
   'Edit the image: keep EXACTLY the same office, camera, framing, light, desk, window, blackboard, bookshelves, the empty '
   'wooden guest chair, Vera standing seen from behind with the backpack and map, and Dabrowski standing behind the desk. '
   'The ONLY change is the office door (the camera stands just inside the door): REMOVE the door leaf at the RIGHT edge of '
   'the picture - on the right edge there is only the bookshelf and plain wall, NO door, NO handle. Instead, at the LEFT '
   'edge of the picture, in the foreground, the single door leaf is hinged on the LEFT and stands OPEN into the room, '
   'turned against the left wall, seen at an angle, its handle on its free edge. ONE door only. EXACTLY TWO people. ' + ANIME),
    'UJ3-18_start_v4': (['klatki/'], ['klatki/odrzucone/UJ3-18_start_v3_perspektywa_drzwi.jpg'], '1708x960',
   'Edit the image: keep EXACTLY the same office, camera, light, desk, window, blackboard, bookshelves, the empty wooden '
   'guest chair, Vera standing seen from behind with the backpack and map, and Dabrowski standing behind the desk. The ONLY '
   'change: REMOVE the door completely - NO door leaf, NO door frame, NO jamb, NO handle anywhere in the picture. At the '
   'LEFT edge there is only the plain painted wall continuing the blackboard wall (and the stacks of books on the floor); '
   'at the RIGHT edge only the bookshelves. Crop the view slightly tighter if needed so that no door is visible. EXACTLY '
   'TWO people. ' + ANIME),
    'UJ3-13_start': (['klatki/'], ['klatki/UJ3-13_klatka0_stara.jpg', P + 'DABROWSKI_P1_30_3_4_lewo.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY the same office, camera, framing, window, desk, papers and light, and Dabrowski SITTING '
   'behind the desk on the green chair, forearms on the desk. The ONLY change: his head is lifted and his eyes look to the '
   'LEFT and SLIGHTLY UPWARDS (at a woman STANDING in front of the desk, who is OFF-SCREEN), NOT down at the desk. '
   'EXACTLY ONE person in the whole picture: Dabrowski. NOBODY else - no woman, no shoulder, no hair, no figure in the '
   'foreground or at the edges of the frame. Keep the same camera distance as the first image. ' + ANIME),
 'UJ3-15_start_v2': (['klatki/'], ['klatki/UJ3-15_klatka0_stara.jpg', P + 'DABROWSKI_P1_30_3_4_lewo.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY the same close shot, camera, framing, window background and light, and the same man. '
   'The ONLY change: his head is lifted a little and his eyes look to the LEFT and SLIGHTLY UPWARDS, as a man SITTING at '
   'his desk looks at a woman STANDING in front of it - NOT downwards. Attentive, calm face, mouth closed. EXACTLY ONE '
   'person, no bookshelves behind him. ' + ANIME),
 'UJ3-16_start_v2': (['klatki/'], ['klatki/UJ3-16_klatka0_stara.jpg', P + 'DABROWSKI_P1_30_3_4_lewo.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY the same office, camera, framing, light, furniture, and Vera STANDING on the LEFT in '
   'front of the desk next to the wooden guest chair (chair pushed in, empty), with the backpack and the map. The ONLY change '
   'for Dabrowski: he now SITS on the green chair BEHIND the desk on the RIGHT (the chair pulled up to the desk), forearms on '
   'the desk top, facing LEFT and looking SLIGHTLY UPWARDS at standing Vera. EXACTLY TWO people, each once. ' + ANIME),
 'UJ3-18_start_v2': (['klatki/'], ['klatki/UJ3-18_klatka0_stara.jpg', 'referencje/VERA_P1_24_plecak.jpg', 'referencje/M04_gabinet_K1_od_drzwi.jpg'], '1708x960',
   'Edit the first image: keep EXACTLY the same office, camera, framing, light, furniture and Dabrowski standing behind the '
   'desk in front of the window. Add in front of the desk on the near (camera) side, LEFT of centre, the wooden guest chair '
   '(as in the third image) pushed in to the desk front, EMPTY. Next to the chair, on its LEFT side, Vera STANDS, seen from '
   'behind three-quarter, her back and the back of her head to the camera, facing Dabrowski: long straight platinum-blonde '
   'hair, grey-olive sweater, dark trousers, a LARGE dark navy backpack on BOTH shoulders, a folded paper map in her LEFT '
   'hand (as in the second image). She covers only the lower-left part of the desk front; Dabrowski stays fully visible. '
   'EXACTLY TWO people, each once. ' + ANIME),
}
def gen(i):
    (od,), ins, size, prompt = J[i]
    imgs = ['data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode() for p in ins]
    body = {'model': MODEL, 'prompt': prompt, 'size': size, 'response_format': 'b64_json', 'watermark': False,
            'image': imgs[0] if len(imgs) == 1 else imgs}
    req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json',
          'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e:
        print(i, 'HTTP', e.code, e.read().decode()[:400]); return
    out = od + i
    open(out + '.jpg', 'wb').write(base64.b64decode(r['data'][0]['b64_json']))
    json.dump({'prompt': prompt, 'size': size, 'inputs': ins, 'usage': r.get('usage')}, open(out + '.meta.json', 'w'), indent=1)
    print(i, 'OK', r.get('usage'))
if __name__ == '__main__':
    for i in sys.argv[1:]: gen(i)
