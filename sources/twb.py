# Copyright 2027 Paul Maddern (paul@arcadegeek.co.uk)
"""HtmlWriter for The Wild Bunch.

The game's pictures are drawn by its BASIC program, using PRINT, PLOT, DRAW and
CIRCLE. This repeats those commands, using the fonts and coordinates from the
game's own data. The gunfight is drawn by running its BASIC lines.
"""

from math import atan2, cos, hypot, pi as PI, radians, sin, tan

from skoolkit.graphics import Frame, Udg
from skoolkit.skoolhtml import HtmlWriter

# The value for CHARS which selects the main game font, as set by line 5070.
GAME_FONT = 0xFBFE

PLOT_POINTS = 0xF320
TOP_GRADE_SEGMENTS = 0xF35A
ENDING_SEGMENTS = 0xF37B

# The CONTRAST value for INK, which is black on light colours and white on dark
# ones.
CONTRAST = 9

BLOCK = '\x8f'

# Where the BASIC lines which draw the gunfight are. The first five draw the
# street and the cowboy, and the others are drawn on top of them.
GUNFIGHT_STREET = (0xA7CC, 0xA973, 0xAA72, 0xAB9C, 0xABE5)
GUNFIGHT_FRAMES = {
    'ready': (),
    'drawing': (0xACF9,),
    'shooting': (0xAD86,),
    'hit': (0xAEA0, 0xAEEE)
}
GUNFIGHT_HORIZON = 11

# Each shape is the coordinates for PLOT, followed by the parameters for each
# DRAW which carries on from there.

# Line 320.
MOUNTAINS = (
    (92, 136, (5, 9), (3, -5)), (97, 136, (5, 7), (5, -7)),
    (105, 139, (3, 6), (5, -9)), (111, 140, (5, 4), (6, -8)),
)

# Line 9800, which carries on from the last segment at $F35A.
TOP_GRADE_STAR = (
    (139, 137, (-16, 28)), (73, 137, (17, -30)), (107, 78, (16, -30)),
)

# Lines 9870 and 9871.
PRISONER = (
    (108, 95, (28, 0, PI)), (126, 73, (-3, 2)), (116, 86, (12, 0, -PI)),
    (127, 110, (5, 3, -PI / 2)), (117, 110, (-5, 3, PI / 2)),
    (147, 72, (6, -8, -PI / 2)), (97, 72, (-6, -8, PI / 2)),
)

# Lines 7010 to 7065.
FACE = (
    (117, 135, (-7, -17), (18, -10), (0, 15), (10, 12), (8, -17), (-18, -10)),
    (127, 123, (-10, 12), (10, -9), (11, 9)), (145, 120, (15, -2), (-32, -12)),
    (127, 106, (-32, 12), (15, 2)), (111, 112, (6, -30)),
    (145, 112, (-6, -30), (-22, 0, -PI)), (132, 82), (131, 83, (-7, 0)),
    (123, 82), (126, 90), (128, 90), (127, 92), (127, 95), (127, 97),
    (127, 98), (127, 101), (116, 104), (116, 105, (3, 0)), (119, 104),
    (120, 104), (119, 105), (138, 105, (-3, 0)), (136, 104, (-3, 0)),
    (135, 106), (139, 104), (134, 101, (3, 0)), (133, 102), (123, 102),
    (119, 101, (3, 0)), (114, 95, (0, 16)), (113, 98, (0, 13)),
    (112, 105, (0, 7)), (142, 96, (0, 15)), (143, 98, (0, 13)),
    (144, 105, (0, 7)), (138, 70, (0, 10)), (117, 70, (0, 11)),
    (100, 64, (14, 0), (0, 6)), (116, 71), (115, 71, (8, -4), (0, -9)),
    (121, 66), (120, 65, (0, -3)), (119, 61), (118, 61, (-3, 3)),
    (132, 58, (0, 9), (7, 3)), (133, 67, (3, -6), (4, 3), (0, 5)),
    (140, 64, (12, 0)),
)

# The parts of the face which are left out when they're missing.
FACE_PARTS = {
    'no-left-ear': ((144, 108, (4, 0, -PI), (-6, -13)),),
    'no-right-ear': ((112, 108, (-4, 0, PI), (6, -13)),),
    'no-eyebrows': (
        (132, 105), (131, 105), (131, 104), (135, 107, (4, 0)),
        (132, 106, (4, 0)), (123, 104), (123, 105), (122, 105),
        (119, 106, (4, 0)), (116, 107, (5, 0)),
    )
}

# The features which are added to the face.
FACE_FEATURES = {
    'patch-on-right-eye': (
        (115, 107, (6, 0)), (116, 106, (10, 0)), (116, 105, (7, 0)),
        (116, 104, (7, 0)), (116, 103, (7, 0)), (116, 102, (7, 0)),
        (117, 101, (5, 0)),
    ),
    'patch-on-left-eye': (
        (132, 101, (5, 0)), (132, 102, (6, 0)), (132, 103, (7, 0)),
        (132, 104, (7, 0)), (129, 105, (10, 0)), (133, 106, (6, 0)),
        (140, 108), (141, 108),
    ),
    'scar-on-left-cheek': ((136, 89, (-3, 7)),),
    'scar-on-right-cheek': ((119, 89, (3, 7)),),
    'a-left-earing': ((147, 104), (148, 103), (148, 102), (147, 101)),
    'a-right-earing': ((109, 103), (109, 101), (108, 102), (108, 103)),
    'a-moustache': (
        (128, 87, (4, 0)), (128, 86, (4, 0)), (128, 85, (5, 0)), (134, 84),
        (133, 84), (126, 87, (-3, 0)), (126, 86, (-4, 0)), (126, 85, (-4, 0)),
        (121, 84), (122, 84),
    )
}

# Line 7001.
WANTED_BANNER = (
    '   \x8c\x88\x8c\x88 \x84\x8c  \x8c \x8c\x88\x84\x8c\x8c\x8c'
    ' \x8c\x8c\x8c\x88\x84\x8c\x8c',
    '   \x85\x84\x85  \x8a \x8a \x85\x86\x85 \x85 \x8a\x85'
    ' \x85  \x8a \x8a \x86',
    '   \x85\x85\x85  \x8b\x83\x8a \x85\x85\x85   \x8a'
    '  \x85\x83\x82\x88 \x8a \x85',
    '   \x85\x82\x87 \x84\x8e\x84\x8e \x8d\x88\x87  \x84\x8e'
    '  \x8d\x8c\x8c\x8a\x84\x8e\x8c\x82'
)

# Two of the posters: a feature of the face (if it can be seen), the reward at
# the start of the game and the text.
WANTED_POSTERS = {
    'longbough': ('none', 100, (
        (15, 9, 'HARRY LONGBOUGH'),
        (16, 6, 'ALIAS-THE SUNDANCE KID'),
        (17, 2, 'FOR-MURDER:HORSE AND CATTLE'),
        (18, 0, 'RUSTLING:BANK AND TRAIN ROBBERY'),
        (20, 0, 'DESCRIPTION-LIMPS WITH LEFT LEG')
    )),
    'logan': ('patch-on-left-eye', 100, (
        (15, 10, 'HARVEY LOGAN'),
        (16, 2, 'ALIAS-KID CURRY:TOM CAPEHART:'),
        (17, 1, 'BOB NEVILLES'),
        (18, 3, 'FOR-MURDER:TRAIN ROBBERY'),
        (20, 0, 'DESCRIPTION-SEE PICTURE')
    ))
}


class Screen:
    """A Spectrum screen which can be used in the same way as from BASIC."""

    def __init__(self, snapshot, paper, ink=CONTRAST, chars=GAME_FONT):
        self.snapshot = snapshot
        self.chars = chars
        self.paper = paper
        self.ink = ink
        self.bright = self.inverse = self.over = 0
        self.row = self.column = 0
        self.x = self.y = 0
        self.attrs = [[self._attr()] * 32 for _ in range(24)]
        self.data = [[[0] * 8 for _ in range(32)] for _ in range(24)]
        self.printed = set()

    def _attr(self):
        paper = self.paper & 7
        ink = self.ink
        if ink == CONTRAST:
            ink = 0 if paper >= 4 else 7
        return 64 * self.bright + 8 * paper + (ink & 7)

    def _glyph(self, code):
        if 0x80 <= code <= 0x8F:
            # Each bit of a block graphic's code fills a quarter of it.
            top = 0xF0 * (code >> 1 & 1) | 0x0F * (code & 1)
            bottom = 0xF0 * (code >> 3 & 1) | 0x0F * (code >> 2 & 1)
            return [top] * 4 + [bottom] * 4
        start = self.chars + 8 * code
        return self.snapshot[start:start + 8]

    def set_colour(self, code, value):
        """Use one of the colour control codes."""
        if code == 0x10:
            self.ink = value
        elif code == 0x11:
            self.paper = value
        elif code == 0x13:
            self.bright = value
        elif code == 0x14:
            self.inverse = value
        elif code == 0x15:
            self.over = value

    def tab(self, column):
        if column < self.column:
            self.row += 1
        self.column = column

    def print_codes(self, codes):
        """Print character codes, which can include control codes."""
        codes = iter(codes)
        for code in codes:
            if 0x10 <= code <= 0x15:
                self.set_colour(code, next(codes))
            elif code == 0x16:
                self.row, self.column = next(codes), next(codes)
            elif code == 0x17:
                self.tab(next(codes))
            else:
                self._print_code(code)

    def _print_code(self, code):
        if self.column == 32:
            self.column = 0
            self.row += 1
        data = self._glyph(code)
        if self.inverse:
            data = [b ^ 0xFF for b in data]
        if self.over:
            old = self.data[self.row][self.column]
            data = [b ^ o for b, o in zip(data, old)]
        self.data[self.row][self.column] = list(data)
        self.attrs[self.row][self.column] = self._attr()
        self.printed.add((self.row, self.column))
        self.column += 1

    def print_at(self, row, column, text):
        self.row, self.column = row, column
        self.print_codes(ord(c) for c in text)

    def _set_pixel(self, x, y):
        x, y = round(x), 175 - round(y)
        if 0 <= x < 256 and 0 <= y < 176:
            self.data[y // 8][x // 8][y % 8] |= 0x80 >> x % 8

    def plot(self, x, y):
        self.x, self.y = x, y
        self._set_pixel(x, y)

    def draw(self, dx, dy, turn=0):
        if turn:
            self._draw_arc(dx, dy, turn)
        else:
            steps = max(abs(dx), abs(dy), 1)
            for i in range(steps + 1):
                t = i / steps
                self._set_pixel(self.x + t * dx, self.y + t * dy)
        self.x += dx
        self.y += dy

    def _draw_arc(self, dx, dy, turn):
        # The centre is on a line at a right angle to the middle of the chord.
        distance = 0 if abs(turn) == PI else 0.5 / tan(turn / 2)
        cx = self.x + dx / 2 - dy * distance
        cy = self.y + dy / 2 + dx * distance
        radius = hypot(self.x - cx, self.y - cy)
        start = atan2(self.y - cy, self.x - cx)
        steps = 64
        for i in range(steps + 1):
            angle = start + turn * i / steps
            self._set_pixel(cx + radius * cos(angle), cy + radius * sin(angle))

    def circle(self, x, y, radius):
        for i in range(360):
            angle = radians(i)
            self._set_pixel(x + radius * cos(angle), y + radius * sin(angle))

    def draw_shapes(self, shapes):
        for x, y, *lines in shapes:
            self.plot(x, y)
            for line in lines:
                self.draw(*line)

    def draw_segments(self, address, count):
        """Draw segments from memory, in the same way as line 9900."""
        for a in range(address, address + 4 * count, 4):
            self.plot(*self.snapshot[a:a + 2])
            self.draw(*self.snapshot[a + 2:a + 4])

    def frame(self, rows=24):
        return Frame([[Udg(attr, data) for attr, data in zip(*row)]
                      for row in zip(self.attrs[:rows], self.data)], 2)


class BasicLine:
    """Runs a line of the BASIC program which only draws on the screen."""

    def __init__(self, screen, address):
        self.screen = screen
        self.snapshot = screen.snapshot
        self.pos = address + 4
        self.end = self.pos + self._word(address + 2)

    def _word(self, address):
        return self.snapshot[address] + 256 * self.snapshot[address + 1]

    def _next(self):
        self.pos += 1
        return self.snapshot[self.pos - 1]

    def _peek(self):
        while self.snapshot[self.pos] == 0x20:
            self.pos += 1
        return self.snapshot[self.pos]

    def _colours(self):
        while 0x10 <= self._peek() <= 0x15:
            self.screen.set_colour(self._next(), self._next())

    def _number(self):
        sign = 1
        if self._peek() == 0x2D:
            sign = -1
            self.pos += 1
        if self._peek() == 0xB0:
            # VAL "number"
            self.pos += 1
            return sign * int(bytes(self._string()))
        while 0x30 <= self._peek() <= 0x39:
            self.pos += 1
        self._colours()
        # The digits are followed by the value which BASIC uses.
        value = self._word(self.pos + 3)
        self.pos += 6
        return sign * value

    def _numbers(self):
        first = self._number()
        self.pos += 1
        return first, self._number()

    def _string(self):
        self.pos += 1
        codes = []
        while True:
            code = self._next()
            if code == 0x22:
                if self.snapshot[self.pos] != 0x22:
                    return codes
                self.pos += 1
            codes.append(code)

    def _print(self):
        screen = self.screen
        while True:
            self._colours()
            code = self._peek()
            if code in (0x0D, 0x3A):
                return
            if code == 0x22:
                screen.print_codes(self._string())
                continue
            self.pos += 1
            if code == 0xAC:
                screen.row, screen.column = self._numbers()
            elif code == 0xAD:
                screen.tab(self._number())
            elif code == 0xD9:
                screen.ink = self._number()
            elif code == 0xDA:
                screen.paper = self._number()
            elif code == 0x2C:
                # Move to the next half of the screen.
                screen.tab(0 if screen.column >= 16 else 16)
            elif code != 0x3B:
                raise ValueError('Unknown PRINT item: {}'.format(code))

    def run(self):
        while self.pos < self.end:
            code = self._next()
            if code == 0xF4:
                address, value = self._numbers()
                if address == 23606:
                    self.screen.chars = self.screen.chars & 0xFF00 | value
                elif address == 23607:
                    self.screen.chars = self.screen.chars & 0xFF | value * 256
            elif code == 0xF5:
                self._print()
            elif code == 0xF6:
                self.screen.plot(*self._numbers())
            elif code == 0xFC:
                self.screen.draw(*self._numbers())
            elif code not in (0x0D, 0x20, 0x3A):
                raise ValueError('Unknown statement: {}'.format(code))


class WildBunchHtmlWriter(HtmlWriter):
    def gunfight(self, cwd, frame, fname):
        """Draw the gunfight from lines 5019 to 5305.

        :param frame: The name of the frame, from GUNFIGHT_FRAMES.
        :param fname: The name of the image file.
        """
        screen = Screen(self.snapshot, 0, 0)
        for address in GUNFIGHT_STREET + GUNFIGHT_FRAMES[frame]:
            BasicLine(screen, address).run()
        # These lines don't print on every part of the sky and the ground.
        for row in range(24):
            for column in range(32):
                if (row, column) not in screen.printed:
                    paper = 5 if row < GUNFIGHT_HORIZON else 6
                    screen.attrs[row][column] = 8 * paper
        return self._image(screen, cwd, fname, 'Gunfight: {}'.format(frame))

    def town_map(self, cwd, fname):
        """Draw the town map from lines 310 to 325.

        :param fname: The name of the image file.
        """
        screen = Screen(self.snapshot, 2)
        for row in (1, 11):
            screen.print_at(row, 1, '~' * 30)
        for row in range(2, 11):
            screen.print_at(row, 1, '~\x11\x06' + ' ' * 28 + '\x11\x02~')

        screen.paper = 6
        for row, column, text in (
                (2, 9, '4\x82'), (3, 27, 'N'), (4, 27, '^'),
                (5, 3, '5\x14\x01\x87\x14\x00   _'), (6, 9, '_   \x813'),
                (6, 21, '\x811'), (7, 6, '_'), (9, 10, '\x812')
        ):
            screen.print_at(row, column, text)
        screen.draw_shapes(MOUNTAINS)
        screen.circle(219, 144, 12)

        screen.paper = 2
        screen.print_at(13, 2, '1=DRY GULCH : 2=DODGE CITY')
        screen.print_at(14, 2, '3=NUGGET CITY : 4=BULLETVILLE')
        screen.print_at(15, 8, '5=DEADMANS CREEK')
        screen.print_at(16, 7, '-' * 18)
        return self._image(screen, cwd, fname, 'Town map')

    def top_grade(self, cwd, fname):
        """Draw the top grade screen from line 9800.

        :param fname: The name of the image file.
        """
        screen = Screen(self.snapshot, 2)
        screen.draw_segments(TOP_GRADE_SEGMENTS, 8)
        screen.draw(-17, 29)
        screen.draw_shapes(TOP_GRADE_STAR)
        screen.print_at(6, 14, 'TOP')
        screen.print_at(8, 13, 'GRADE')
        screen.print_at(10, 13, 'HERO!')
        self._print_scores(screen, 6412, 0)
        return self._image(screen, cwd, fname, 'Top grade screen')

    def prisoner(self, cwd, fname):
        """Draw the prisoner screen from lines 9870 and 9871.

        :param fname: The name of the image file.
        """
        screen = Screen(self.snapshot, 2, 0)
        for row in (2, 14):
            screen.print_at(row, 9, BLOCK * 13)
        screen.paper = 5
        for row in range(3, 14):
            screen.print_at(row, 9, BLOCK + '  \x8a' * 3 + '  ' + BLOCK)
        screen.paper = 2
        screen.draw_segments(ENDING_SEGMENTS, 29)
        for address in range(PLOT_POINTS, PLOT_POINTS + 56, 2):
            screen.plot(*self.snapshot[address:address + 2])
        screen.draw_shapes(PRISONER)
        self._print_scores(screen, 0, 0)
        return self._image(screen, cwd, fname, 'Prisoner screen')

    def rip(self, cwd, fname):
        """Draw the R.I.P. screen from line 9850.

        :param fname: The name of the image file.
        """
        screen = Screen(self.snapshot, 2, 0)
        for row in range(1, 14):
            screen.print_at(row, 13, BLOCK * 3)
        for row in range(4, 7):
            screen.print_at(row, 10, BLOCK * 9)
        screen.paper, screen.ink = 0, CONTRAST
        screen.print_at(5, 12, 'R.I.P')
        screen.paper = 2
        self._print_scores(screen, 728, 728)
        return self._image(screen, cwd, fname, 'R.I.P. screen')

    def poster(self, cwd, name, fname):
        """Draw a wanted poster from lines 7000 to 7140.

        :param name: The name of the poster, from WANTED_POSTERS.
        :param fname: The name of the image file.
        """
        feature, reward, text = WANTED_POSTERS[name]
        screen = Screen(self.snapshot, 7)
        for row, codes in enumerate(WANTED_BANNER):
            screen.print_at(row, 0, codes)
        for left, right, row, word in (
                (4, 23, 7, 'DEAD'), (5, 24, 9, 'OR'), (4, 23, 11, 'ALIVE'),
                (4, 23, 13, '${}'.format(reward))
        ):
            screen.print_at(row, left, word)
            screen.print_at(row, right, word)
        self._draw_face(screen, feature)
        for row, column, line in text:
            screen.print_at(row, column, line)
        screen.paper = 2
        screen.print_at(22, 0, ' ' * 35 + 'PRESS ENTER TO CONTINUE' + BLOCK)
        screen.print_codes([0x20] * 5)
        return self._image(screen, cwd, fname, 'Wanted poster')

    def face(self, cwd, feature, fname):
        """Draw the face from a wanted poster.

        :param feature: The name of a feature from FACE_PARTS or FACE_FEATURES,
                        or 'none'.
        :param fname: The name of the image file.
        """
        screen = Screen(self.snapshot, 7)
        self._draw_face(screen, feature)
        alt = 'Face: {}'.format(feature.replace('-', ' '))
        return self._image(screen, cwd, fname, alt, 22)

    def _draw_face(self, screen, feature):
        screen.draw_shapes(FACE)
        for name, shapes in FACE_PARTS.items():
            if name != feature:
                screen.draw_shapes(shapes)
        screen.draw_shapes(FACE_FEATURES.get(feature, ()))

    def _print_scores(self, screen, score, best):
        # Line 9525, with some example scores.
        screen.ink = CONTRAST
        screen.print_at(17, 5, 'YOU HAVE SCORED {}'.format(score))
        screen.print_at(19, 4, 'BEST SCORE SO FAR IS {}'.format(best))
        screen.print_at(21, 4, 'BY POBTASTIC')
        screen.print_at(23, 0, 'PRESS ENTER FOR ANOTHER GAME' + BLOCK)

    def _image(self, screen, cwd, fname, alt, rows=24):
        return self.handle_image(screen.frame(rows), fname, cwd, alt)
