/*
0	Main
10	Help
50	Add s32
60	Subtract s32
70	Multiply s32
80	Divide s32
90	Insert mode
100	Save
110	Load
500	Positive scroll menu [+]
600	Negative scroll menu [-]
700 Multiply scroll menu [*]

*INTERFACE KEYS*
[F1] - Help
[F2] - Zero [ctrl]+[del] / [ctrl]+[bksp]
[F3] - +/- (intelligent) Carryover ([[] = +CO, []] = -CO)
[F4] - 
[F5] - Add S32
[F6] - Subtract S32
[F7] - Multiply S32
[F8] - Divide S32
[F9] - Toggle input mode [alt]+[arrow] / [alt]+[numpad]
[F10]- Save [ctrl]+[S]
[F11]- Load [ctrl]+[L]
[F12]- Quit [ctrl]+[Q] / [ctrl]+[X] / [esc]

[-] x 1 - Negative number entry
    x 2 - Negate (must be followed by enter)
    x 3 - Subtract s32 (must be followed by enter)
[=]/[+] x 1 - Add cell
        x 2 - Add s32
[*] x 1 - Scalar multiply
    x 2 - Multiply s32
[/] - Divide?
[del]/[bksp] - Clear cell (zero cell)
[alt]+[arrow] / [alt]+[numpad] - Input mode
[ctrl]+[arrow] - Move to head / tail of row / column
[pgdn]/[pgup] - move cursor up / down by ((rows in viewing window) - 1)
[[] / []] - Force +'ve/-'ve carryover
[ins] - shift mode ([arrow] keys shift in zeros)
[shift]+[F1-F12] - Number slot (1-12)
[ctrl]+[F1-F12] - Copy number
[ctrl]+[enter] - Do all trivial carryovers
[alt]+[home] - Place cursor at absolute total max digit - more for debugging

*/

#include <stdio.h>
#include <conio.h>
#include <string.h>
#include "StaticMDN.h"

class Interface
{
public:
	Interface();
	void displayall(StaticMDN * ps32slot[12]);
	int dokeyfunctions(StaticMDN * ps32slot[12]);

private:
	int inputmode, numberslot, rowstart, rowfinish, menu,
		submenu, cursorx, cursory, maxX, maxY, minX, minY,
		viewsize, noredisplay, tempnumberslot;
	int negative;
	char message[64], inputarrow[3], title[16];
	void menu0key0functions(StaticMDN * ps32slot[12]);
	int menu0key224functions(StaticMDN * ps32slot[12]);
	void menu50key0functions(StaticMDN * ps32slot[12]);
	void menu50key224functions(StaticMDN * ps32slot[12]);
	void menu90key0functions(StaticMDN * ps32slot[12]);
	void menu90key224functions(StaticMDN * ps32slot[12]);
	void menu500key224functions(StaticMDN * ps32slot[12]);
	void menu600key224functions(StaticMDN * ps32slot[12]);
	void displaymenu(void);
	void fletch(void);
	void entitle(void);
	void movecursor(int direction, bool entry);
	int confirm(void);
	void execute506070(StaticMDN * ps32slot[12]);
	void save( StaticMDN * ps32slot[12] );
	void load( StaticMDN * ps32slot[12] );
};
