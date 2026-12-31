# include "Interface.h"

Interface::Interface()
{
	maxX = 15;
	maxY = 15;
	minX = -16;
	minY = -16;
	inputmode = numberslot = menu = submenu = negative =
		cursorx = cursory = noredisplay = tempnumberslot = 0;
	rowstart = 9, rowfinish = -9;
	viewsize = rowstart - rowfinish;
	strcpy(message, "                                                               \0");
	strcpy(inputarrow, "  \0");
	strcpy(title, "               \0");
}

void Interface::displayall(StaticMDN * ps32slot[12])
{
	if (!noredisplay)
	{
	// Displaying header
		char tempch[2];
		int value;
		value = ps32slot[numberslot]->getcell(cursorx, cursory);
		if (negative == 1)
			strcpy(tempch, "N");
		else
			strcpy(tempch, " ");
		this->fletch();
		this->entitle();
		printf("\nSlot %i (%i, %i) = %i (Rows %i - %i)  %s  %s %s\n",
			numberslot + 1, cursorx, cursory, value, rowstart, rowfinish,
			title, inputarrow, tempch);
		// Initial /n to get off end of bottom line 
	// Displaying number
		ps32slot[numberslot]->display(0, 0, rowstart, rowfinish,
			cursorx, cursory);
	// Displaying menu
		this->displaymenu();
	// Displaying footer
		printf("%s\n", message);
		strcpy(message, " ");
	}
	noredisplay = 0;
}
	
int Interface::dokeyfunctions(StaticMDN * ps32slot[12])
{
	int keyin = 0, keyin2 = 0;
	switch (menu)
	{
	case 0: // main
	case 10: // help0
	case 11: // help1
	case 12: // help2
		{
			while(!_kbhit()) {}
			keyin = _getch();
			switch (keyin)
			{
			case 0: // special key code
				{
					this->menu0key0functions(ps32slot);
					break;
				}
			case 224: // special key code
				{
					int temp;
					temp = this->menu0key224functions(ps32slot);
					if (temp == 1)
						return 1;
					break;
				}
		// *** REGULAR KEYS ***
			// 1 - 26 [ctrl]+[a-z] - not used except as below
			// do not use ctrl+c or ctrl+j
			case 8: // [bksp] - set cell to zero, go back
				{
					int backmove;
					if (inputmode != 8) // this section causes the cursor to move opposite of inputmode
					{
						backmove = inputmode + 4;
						if (backmove > 7)
							backmove -= 8;
						this->movecursor(backmove, true);
					}
					ps32slot[numberslot]->putcell(cursorx, cursory, 0);
					break;
				}
			case 9: // [tab] - move in inputmode direction
				{
					this->movecursor(inputmode, false);
					break;
				}
			case 10: // [ctrl]+[enter] - Do all trivial carryovers
				{
					ps32slot[numberslot]->TCOall();
					break;
				}
			case 12: // [ctrl]+[L] - Load
				{
					this->load(ps32slot);
					break;
				}
			case 13: // [enter] - same as down arrow
				{
					this->movecursor(6, false);
					break;
				}
			case 19: // [ctrl]+[S] - Save
				{
					this->save(ps32slot);
					break;
				}
			case 17: // [ctrl]+[Q] - Quit
			case 24: // [ctrl]+[X]
			case 27: // [esc]
				{
					int goahead;
					printf( "Really quit (Y/N)? [y]" );
					goahead = this->confirm();
					if (goahead)
						return 1;
					else
						strcpy(message, "Quit aborted" );
					break;
				}
			// 32 [space] - not used in main menu
			case 127: // [ctrl]+[bksp] - s32 zero
				{
					int goahead;
					printf( "Zero entire number (Y/N)? [y]" );
					goahead = this->confirm();
					if (goahead)
					{
						ps32slot[numberslot]->zero();
						strcpy(message, "Zeroing successful");
					}
					else
						strcpy(message, "Zeroing cancelled" );
					break;
				}
			case 148: // [ctrl]+[tab] - cycle to next number slot
				{
					numberslot++;
					if (numberslot > 11)
						numberslot = 0;
					break;
				}
			case 91: // [[] x Carryover-all
				{
					ps32slot[numberslot]->TCOx();
					break;
				}
			case 93: // []] y carryover-all
				{
					ps32slot[numberslot]->TCOy();
					break;
				}
				
				/* // [[] - force +'ve carryover
				   // []] - force -'ve carryover
				{
					int cell, carry;
					carry = -1 * (keyin - 92);
					cell = ps32slot[numberslot]->getcell(cursorx, cursory);
					if ((cell * carry) > 0)
					{
						ps32slot[numberslot]->ncarryover(cursorx, cursory, carry);
						strcpy(message, "Carryover successful");
					}
					else
						strcpy(message, "Invalid carryover");
					break;
				}
				*/
			case 61: // [=] - interpret as [+]
			case 43: // [+] - addition menu
				{
					if (negative == 1)
					{
						negative = 0;
					}
					else
					{
						menu = 500;
						submenu = 1;
					}
					// 1 - add cell
					// 2 - add s32
					break;
				}
			case 45: // [-] - negative
				{
					if (negative == 0)
					{
						negative = 1;
					}
					else
					{
						menu = 600;
						submenu = 1;
						negative = 0;
					}
					break;
				}
			case 42: // [*] - multiply menu
				{
					menu = 700;
					submenu = 1;
					// 1 - scalar multiply
					// 2 - multiply s32
					break;
				}
			case 122: // [/] - divide
				{
					menu = 80;
					submenu = 0;
					tempnumberslot = numberslot;
					break;
				}

			case 48: // [0]
			case 49: // [1]
			case 50: // [2]
			case 51: // [3]
			case 52: // [4]
			case 53: // [5]
			case 54: // [6]
			case 55: // [7]
			case 56: // [8]
			case 57: // [9]

			case 65: // [A] - 10
			case 66: // [B] - 11
			case 67: // [C] - 12
			case 68: // [D] - 13
			case 69: // [E] - 14
			case 70: // [F] - 15
			case 71: // [G] - 16
			case 72: // [H] - 17
			case 73: // [I] - 18
			case 74: // [J] - 19
			case 75: // [K] - 20
			case 76: // [L] - 21
			case 77: // [M] - 22
			case 78: // [N] - 23
			case 79: // [O] - 24
			case 80: // [P] - 25
			case 81: // [Q] - 26
			case 82: // [R] - 27
			case 83: // [S] - 28
			case 84: // [T] - 29
			case 85: // [U] - 30
			case 86: // [V] - 31

			case 97: // [a] - 10
			case 98: // [b] - 11
			case 99: // [c] - 12
			case 100: // [d] - 13
			case 101: // [e] - 14
			case 102: // [f] - 15
			case 103: // [g] - 16
			case 104: // [h] - 17
			case 105: // [i] - 18
			case 106: // [j] - 19
			case 107: // [k] - 20
			case 108: // [l] - 21
			case 109: // [m] - 22
			case 110: // [n] - 23
			case 111: // [o] - 24
			case 112: // [p] - 25
			case 113: // [q] - 26
			case 114: // [r] - 27
			case 115: // [s] - 28
			case 116: // [t] - 29
			case 117: // [u] - 30
			case 118: // [v] - 31
				{
					int putvalue;
					if (keyin < 58)
						putvalue = keyin - 48;
					if ((keyin < 87) && (keyin >64))
						putvalue = keyin - 55;
					else if (keyin > 96)
						putvalue = keyin - 87;
					if (putvalue < ps32slot[0]->getbase())
					{
						putvalue = putvalue - (2 * negative * putvalue);
						ps32slot[numberslot]->putcell(cursorx, cursory, putvalue);
						this->movecursor(inputmode, true);
						negative = 0;
					}
					else
						noredisplay = 1;
					break;
				}
			default:
				{
					noredisplay = 1;
					break;
				}

			} // keyin switch
			break;
		}
	case 1: //menu
		{
			break;
		}
	case 50: //Add s32
	case 60: //Subtract s32
	case 70: //Multiply s32
	case 80: //Divide s32
		{
			while(!_kbhit()) {}
			keyin = _getch();
			switch (keyin)
			{
			case 0: // special key code
				{
					this->menu50key0functions(ps32slot);
					break;
				}
			case 224: // special key code
				{
					this->menu50key224functions(ps32slot);
					break;
				}
			case 13: // [Enter] - execute
			case 32: // [Space] - execute
				{
					this->execute506070(ps32slot);
					break;
				}
			case 27: // [ESC] - cancel
				{
					menu = 0;
					submenu = 0;
					break;
				}
			} // switch keyin, menu50
			break;
		} // case menu == 50
	case 90: // shift mode
		{
			while(!_kbhit()) {}
			keyin = _getch();
			switch (keyin)
			{
			case 0: // special key code
				{
					this->menu90key0functions(ps32slot);
					break;
				}
			case 224: // special key code
				{
					this->menu90key224functions(ps32slot);
					break;
				}
			case 13: // [enter] - exit
			case 27: // [esc] - exit
				{
					menu = 0;
					submenu = 0;
					break;
				}
			default:
				{
					noredisplay = 1;
					break;
				}
			}
			break;
		} // case menu = 90
	case 500: //Positive scroll menu
	case 700: //Multiply scroll menu
		{
			while(!_kbhit()) {}
			keyin = _getch();
			switch (keyin)
			{
			// 0 code keys not used
			case 224: // special key code
				{
					this->menu500key224functions(ps32slot);
					break;
				}
			case 13: // [enter] - execute
			case 32: // [Space] - execute
				{
					if (submenu == 0) // cancel
						menu = 0;
					else if ((submenu == 1) && (menu == 500)) // addcell
					{
						int value;
						strcpy(message, "Add what value?");
						this->displayall(ps32slot);
						scanf( "%i", &value);
						ps32slot[numberslot]->addcell(cursorx, cursory, value);
						menu = 0;
						submenu = 0;
					}
					else if ((submenu == 1) && (menu == 700)) // scalar multiply
					{
						int value;
						strcpy(message, "Multiply by what value?");
						this->displayall(ps32slot);
						scanf( "%i", &value);
						ps32slot[numberslot]->scalarmultiply(value);
						menu = 0;
						submenu = 0;
					}
					else if (submenu == 2) // add s32 | multiply s32
					{
						menu = menu / 10; // to allow for menu 500 and 700
						submenu = 0;
						tempnumberslot = numberslot;
					}
					break;
				}
			case 27: // [esc] - cancel
				{
					menu = 0;
					submenu = 0;
					break;
				}
			case 43: // [+] - toggle between submenu 1 and 2, addition only
			case 61: // [=] - treat as [+]
				{
					if (menu == 500)
					{
						submenu++;
						if (submenu > 2)
							submenu = 1;
					}
					else // menu == 700 - do nothing
						noredisplay = 1;
					break;
				}
			case 42: // [*] - toggle between submenu 1 and 2, multiply only
				{
					if (menu == 700)
					{
						submenu++;
						if (submenu > 2)
							submenu = 1;
					}
					else // menu == 500 - do nothing
						noredisplay = 1;
					break;
				}
			default:
				{
					noredisplay = 1;
					break;
				}
			} // keyin switch
			break; // case 500|700, positive|multiply scroll menu
		}
	case 600: //Negative scroll menu
		{
			while(!_kbhit()) {}
			keyin = _getch();
			switch (keyin)
			{
			// 0 code keys not used
			case 224: // special key code
				{
					this->menu600key224functions(ps32slot);
					break;
				}
			case 13: // [enter] - execute
			case 32: // [space] - execute
				{
					if (submenu == 0) // cancel
						menu = 0;
					else if (submenu == 1) // subtract cell
					{
						int value;
						strcpy(message, "Subtract what value?");
						this->displayall(ps32slot);
						scanf( "%i", &value);
						ps32slot[numberslot]->addcell(cursorx, cursory, -value);
						menu = 0;
						submenu = 0;
					}
					else if (submenu == 2) // negate all
					{
						ps32slot[numberslot]->scalarmultiply(-1);
						menu = 0;
						submenu = 0;
					}
					else if (submenu == 3) // subtract s32
					{
						menu = 60;
						submenu = 0;
					}
					break;
				}
			case 27: // [esc] - cancel
				{
					menu = 0;
					submenu = 0;
					break;
				}
			case 45: // [-] - scroll through submenu 1-3, not 0
				{
					submenu++;
					if (submenu > 3)
						submenu = 1;
					break;
				}
			default:
				{
					noredisplay = 1;
					break;
				}
			} // keyin switch, menu 600
			break;
		}//menu500
	case 1000: //debug
		{
			while(!_kbhit()) {}
			keyin = _getch();
			menu = 0;
			break;
		} // menu 1000
	} // switch menu
	return 0;
}

// *** PRIVATE MEMBER FUNCTIONS ***

void Interface::menu0key0functions(StaticMDN * ps32slot[12])
{
	int keyin2;
	keyin2 = _getch();
	switch (keyin2)
	{
	case 59: //[F1] - Help
		{
			if (menu == 0)
				menu = 10;
			else
			{
				menu++;
				if (menu > 12)
					menu = 0;
			}
			break;
		}
	case 60: //[F2] - Zero all
		{
			int goahead, count;
			printf( "Zero ALL numbers (Y/N)? [y]" );
			goahead = this->confirm();
			if (goahead)
			{
				for (count = 0; count < 12; count++)
					ps32slot[count]->zero();
				strcpy(message, "Zeroing successful");
			}
			else
				strcpy(message, "Zeroing cancelled" );
			break;
		}
	case 61: //[F3] - Intelligent +/- Carryover
		{
			int cell, carry;
			cell = ps32slot[numberslot]->getcell(cursorx, cursory);
			if (cell > 0)
				carry = 1;
			else if (cell < 0)
				carry = -1;
			else
				carry = 0;
			if (carry != 0)
			{
				ps32slot[numberslot]->ncarryover(cursorx, cursory, carry);
				strcpy(message, "Carryover successful");
			}
			else
				strcpy(message, "Invalid carryover");
			break;
		}
	case 62: //[F4] - Testing
		{
			int diagmax, diagmin;
			double magnitude, amagnitude;
			menu = 1000;
			submenu = 0;
			this->displayall(ps32slot);
			diagmax = ps32slot[numberslot]->finddiagmax();
			diagmin = ps32slot[numberslot]->finddiagmin();
			magnitude = ps32slot[numberslot]->magnitude(3, false);
			amagnitude = ps32slot[numberslot]->magnitude(3, true);
			printf(" Diagmax = %d  Diagmin = %d  Magnitude = %f \n", diagmax, diagmin, magnitude);
			printf(" Absolute magnitude = %f   {Press any key}\n", amagnitude);
			noredisplay = 1;
			break;
		}
	case 63: //[F5] - + s32
		{
			menu = 50;
			submenu = 0;
			tempnumberslot = numberslot;
			break;
		}
	case 64: //[F6] - - s32
		{
			menu = 60;
			submenu = 0;
			tempnumberslot = numberslot;
			break;
		}
	case 65: //[F7] - x s32
		{
			menu = 70;
			submenu = 0;
			tempnumberslot = numberslot;
			break;
		}
	case 66: //[F8] - / s32
		{
			menu = 80;
			submenu = 0;
			tempnumberslot = numberslot;
			break;
		}
	case 67: //[F9] - Input mode
		{
			inputmode++;
			if (inputmode > 8)
				inputmode = 0;
			break;
		}
	case 68: //[F10] - Save
		{
			this->save(ps32slot);
			break;
		}
	case 84: // [shift]+[F1] - Switch to slot1
	case 85: // [shift]+[F2] - Switch to slot2
	case 86: // [shift]+[F3] - Switch to slot3
	case 87: // [shift]+[F4] - Switch to slot4
	case 88: // [shift]+[F5] - Switch to slot5
	case 89: // [shift]+[F6] - Switch to slot6
	case 90: // [shift]+[F7] - Switch to slot7
	case 91: // [shift]+[F8] - Switch to slot8
	case 92: // [shift]+[F9] - Switch to slot9
	case 93: // [shift]+[F10] - Switch to slot10
		{
			numberslot = (keyin2 - 84);
			break;
		}
	case 94: // [ctrl]+[F1] - Copy slot1
	case 95: // [ctrl]+[F2] - Copy slot2
	case 96: // [ctrl]+[F3] - Copy slot3
	case 97: // [ctrl]+[F4] - Copy slot4
	case 98: // [ctrl]+[F5] - Copy slot5
	case 99: // [ctrl]+[F6] - Copy slot6
	case 100: // [ctrl]+[F7] - Copy slot7
	case 101: // [ctrl]+[F8] - Copy slot8
	case 102: // [ctrl]+[F9] - Copy slot9
	case 103: // [ctrl]+[F10] - Copy slot10
		{
			int goahead = 0;
			printf( "Overwrite slot %i (Y/N)? [y]", keyin2 - 93 );
			goahead = this->confirm();
			if (goahead)
			{
				*ps32slot[keyin2 - 94] = *ps32slot[numberslot];
				strcpy(message, "Copy successful" );
			}
			else
				strcpy(message, "Copy aborted" );
			break;
		}
	//104 - 113 [alt]+[F1-F10] - Not used
	case 151: // [alt]+[home] - find absolute total max
		{
			int maxx, maxy, maxmag;
			ps32slot[numberslot]->findtotalmax(0, 0, maxx, maxy, maxmag);
			if (maxmag == 0)
				strcpy(message, "No maximum found");
			else
			{
				cursorx = maxx;
				cursory = maxy;
				if (cursory < rowfinish)
				{
					rowfinish = cursory;
					rowstart = rowfinish + viewsize;
				}
				else if (cursory > rowstart)
				{
					rowstart = cursory;
					rowfinish = rowstart - viewsize;
				}
			}
			break;
		}
	case 152: // [alt]+[up] - set input mode
	case 141: // [ctrl]+[8numpad]
		{
			if (inputmode != 6)
				inputmode = 2;
			else
				inputmode = 8;
			break;
		}
	case 155: // [alt]+[left] - set input mode
	case 115: // [ctrl]+[4numpad]
		{
			if (inputmode != 0)
				inputmode = 4;
			else
				inputmode = 8;
			break;
		}
	case 157: // [alt]+[right] - set input mode
	case 116: // [ctrl]+[6numpad] 
		{
			if (inputmode != 4)
				inputmode = 0;
			else
				inputmode = 8;
			break;
		}
	case 160: // [alt]+[down] - set input mode
	case 145: // [ctrl]+[2numpad]
		{
			if (inputmode != 2)
				inputmode = 6;
			else
				inputmode = 8;
			break;
		}
	case 117: // [ctrl]+[1] - set input mode
		{
			if (inputmode != 1)
				inputmode = 5;
			else
				inputmode = 8;
			break;
		}
	case 118: // [ctrl]+[3numpad] - set input mode
		{
			if (inputmode != 3)
				inputmode = 7;
			else
				inputmode = 8;
			break;
		}
	case 119: // [ctrl]+[7numpad] - set input mode
		{
			if (inputmode  != 7)
				inputmode = 3;
			else
				inputmode = 8;
			break;
		}
	case 132: // [ctrl]+[9numpad] - set input mode
		{
			if (inputmode != 5)
				inputmode = 1;
			else
				inputmode = 8;
			break;
		}
	// 146 - [ctrl]+[0numpad] - not used
	// 147 - [ctrl]+[.numpad] - not used
	// [alt]+key - not used:
	// 162 ins, 151 home, 153 pgup, 161 pgdn, 159 end, 163 del
	default:
		{
			noredisplay = 1;
			break;
		}
	}
}

int Interface::menu0key224functions(StaticMDN * ps32slot[12])
{
	int keyin2;
	keyin2 = _getch();
	switch (keyin2)
	{
	case 133: // [F11] - Load
		{
			this->load(ps32slot);
			break;
		}
	case 134: // [F12] - Quit
		{
			int goahead;
			printf( "Really quit (Y/N)? [y]" );
			goahead = this->confirm();
			if (goahead)
				return 1;
			else
				strcpy(message, "Quit aborted" );
			break;
		}
	case 135: // [shift]+[F11] - Switch to slot 11
	case 136: // [shift]+[F12] - Switch to slot 12
		{
			numberslot = keyin2 - 125;
			break;
		}
	case 137: // [ctrl]+[F11] - Copy slot 11
	case 138: // [ctrl]+[F12] - Copy slot 12
	{
			int goahead = 0;
			printf( "Overwrite slot %i (Y/N)? [y]", keyin2 - 126 );
			goahead = this->confirm();
			if (goahead)
			{
				*ps32slot[keyin2 - 127] = *ps32slot[numberslot];
				strcpy(message, "Copy successful" );
			}
			else
				strcpy(message, "Copy aborted" );
			break;
		}
	// 139, 140: [alt]+[F11-F12] not used
	case 72: // [up] - move cursor up
		{
			this->movecursor(2, false);
			break;
		}
	case 80: // [down] - move cursor down
		{
			this->movecursor(6, false);
			break;
		}
	case 75: // [left] - move cursor left
		{
			this->movecursor(4, false);
			break;
		}
	case 77: // [right] - move cursor right
		{
			this->movecursor(0, false);
			break;
		}
	case 141: // [ctrl]+[up] - move cursor to maxcol
		{
			int temp;
			temp = ps32slot[numberslot]->findcolmax(cursorx);
			if (temp == -17)
				temp = maxY;
			if (cursory != temp)
				cursory = temp;
			else
				cursory = maxY;
			if (cursory < rowfinish)
			{
				rowfinish = cursory;
				rowstart = rowfinish + viewsize;
			}
			else if (cursory > rowstart)
			{
				rowstart = cursory;
				rowfinish = rowstart - viewsize;
			}
			break;
		}
	case 145: // [ctrl]+[down] - move cursor to mincol
		{
			int temp;
			temp = ps32slot[numberslot]->findcolmin(cursorx);
			if (temp == 16)
				temp = minY;
			if (cursory != temp)
				cursory = temp;
			else
				cursory = minY;
			if (cursory < rowfinish)
			{
				rowfinish = cursory;
				rowstart = rowfinish + viewsize;
			}
			else if (cursory > rowstart)
			{
				rowstart = cursory;
				rowfinish = rowstart - viewsize;
			}
			break;
		}
	case 115: // [ctrl]+[left] - move cursor to minrow
		{
			int temp;
			temp = ps32slot[numberslot]->findrowmin(cursory);
			if (temp == 16)
				temp = minX;
			if (cursorx == temp)
				cursorx = minX;
			else
				cursorx = temp;
			break;
		}
	case 116: // [ctrl]+[right] - move cursor to maxrow
		{
			int temp;
			temp = ps32slot[numberslot]->findrowmax(cursory);
			if (temp == -17)
				temp = maxX;
			if (cursorx == temp)
				cursorx = maxX;
			else
				cursorx = temp;
			break;
		}
	case 71: // [home] - set cursorx to zero (or both x,y)
		{
			if (cursorx == 0)
			{
				cursory = 0;
				if (rowfinish > 0)
				{
					rowfinish = 0;
					rowstart = rowfinish + viewsize;
				}
				else if (rowstart < 0)
				{
					rowstart = 0;
					rowfinish = rowstart - viewsize;
				}
			}
			else
				cursorx = 0;
			break;
		}
	case 79: // [end] - set cursory to zero (or both x,y)
		{
			if (cursory == 0)
			{
				cursorx = 0;
			}
			else
			{
				cursory = 0;
				if (rowfinish > 0)
				{
					rowfinish = 0;
					rowstart = rowfinish + viewsize;
				}
				else if (rowstart < 0)
				{
					rowstart = 0;
					rowfinish = rowstart - viewsize;
				}
			}
			break;
		}
	case 82: // [ins] - shift mode
		{
			menu = 90;
			submenu = 0;
		}
	// 146 [ctrl]+[ins] - not used
	// 79, 117 - [end], [ctrl]+[end] - not used
	case 117: // [ctrl]+[end] - reset view, cursor
	case 119: // [ctrl]+[home] - reset view, cursor
		{
			cursorx = cursory = 0;
			rowstart = viewsize / 2;
			rowfinish = -rowstart;
			break;
		}
	case 73: // [pgup] - page up
		{
			if ((cursory + viewsize - 1) > maxY)
			{
				cursory = maxY;
				rowstart = maxY;
				rowfinish = rowstart - viewsize;
			}
			else
			{
				cursory = cursory + viewsize - 1;
				if (rowstart < cursory)
				{
					rowstart = cursory;
					rowfinish = rowstart - viewsize;
				}
			}
			break;
		}
	case 81: // [pgdn] - page down
		{
			if ((cursory - viewsize + 1) < minY)
			{
				cursory = minY;
				rowfinish = minY;
				rowstart = rowfinish + viewsize;
			}
			else
			{
				cursory = cursory - viewsize + 1;
				if (rowfinish > cursory)
				{
					rowfinish = cursory;
					rowstart = rowfinish + viewsize;
				}
			}
			break;
		}
	case 83: // [del] - set cell to zero
		{
			ps32slot[numberslot]->putcell(cursorx, cursory, 0);
			break;
		}
	case 147: // [ctrl]+[del] - zero s32
		{
			int goahead;
			printf( "Zero entire number (Y/N)? [y]" );
			goahead = this->confirm();
			if (goahead)
			{
				ps32slot[numberslot]->zero();
				strcpy(message, "Zeroing successful");
			}
			else
				strcpy(message, "Zeroing cancelled" );
			break;
		}
	default:
		{
			noredisplay = 1;
			break;
		}
	}
	return 0;
}

void Interface::menu50key0functions(StaticMDN * ps32slot[12])
{ // also serves menu 60, 70, possibly 80
	int keyin2;
	while(!_kbhit()) {}
	keyin2 = _getch();
	switch(keyin2)
	{
	case 59: // [F1] - slot 1
	case 60: // [F2] - slot 2
	case 61: // [F3] - slot 3
	case 62: // [F4] - slot 4
	case 63: // [F5] - slot 5
	case 64: // [F6] - slot 6
	case 65: // [F7] - slot 7
	case 66: // [F8] - slot 8
	case 67: // [F9] - slot 9
	case 68: // [F10] - slot 10
		{
			submenu = keyin2 - 58;
			this->execute506070(ps32slot);
			break;
		}
	case 84: // [Shift]+[F1] - View slot 1
	case 85: // [Shift]+[F2] - View slot 2
	case 86: // [Shift]+[F3] - View slot 3
	case 87: // [Shift]+[F4] - View slot 4
	case 88: // [Shift]+[F5] - View slot 5
	case 89: // [Shift]+[F6] - View slot 6
	case 90: // [Shift]+[F7] - View slot 7
	case 91: // [Shift]+[F8] - View slot 8
	case 92: // [Shift]+[F9] - View slot 9
	case 93: // [Shift]+[F10] - View slot 10
		{
			numberslot = keyin2 - 84;
			submenu = keyin2 - 83;
			break;
		}
	default:
		{
			noredisplay = 1;
			break;
		}
	} //keyin2
}

void Interface::menu50key224functions(StaticMDN * ps32slot[12])
{
	int keyin2;
	while (!_kbhit()) {}
	keyin2 = _getch();
	switch (keyin2)
	{
	case 133: // [F11] - execute slot 11
	case 134: // [F12] - execute slot 12
		{
			submenu = keyin2 - 122;
			this->execute506070(ps32slot);
			break;
		}
	case 135: // [Shift]+[F11] - View slot 11
	case 136: // [Shift]+[F12] - View slot 12
		{
			numberslot = keyin2 - 125;
			submenu = keyin2 - 124;
			break;
		}
	case 75: // [Left]- Move menu cursor left
		{
			submenu--;
			if (submenu < 0)
				submenu = 12;
			break;
		}
	case 77: // [Right] - Move menu cursor right
		{
			submenu++;
			if (submenu > 12)
				submenu = 0;
			break;
		}
	default:
		{
			noredisplay = 1;
			break;
		}
	} // switch keyin2 menu 50
}

void Interface::menu90key0functions(StaticMDN * ps32slot[12])
{
	int keyin2;
	while (!_kbhit()) {}
	keyin2 = _getch();
	switch (keyin2)
	{
	case 84: // [shift]+[F1] - Switch to slot1
	case 85: // [shift]+[F2] - Switch to slot2
	case 86: // [shift]+[F3] - Switch to slot3
	case 87: // [shift]+[F4] - Switch to slot4
	case 88: // [shift]+[F5] - Switch to slot5
	case 89: // [shift]+[F6] - Switch to slot6
	case 90: // [shift]+[F7] - Switch to slot7
	case 91: // [shift]+[F8] - Switch to slot8
	case 92: // [shift]+[F9] - Switch to slot9
	case 93: // [shift]+[F10] - Switch to slot10
		{
			numberslot = (keyin2 - 84);
			break;
		}
	default:
		{
			noredisplay = 1;
			break;
		}
	} //keyin2 switch, menu90 key0
}

void Interface::menu90key224functions(StaticMDN * ps32slot[12])
{
	int keyin2;
	while (!_kbhit()) {}
	keyin2 = _getch();
	switch (keyin2)
	{
	case 72: // [up] - shift up
		{
			ps32slot[numberslot]->pan(0, 1);
			break;
		}
	case 75: // [left] - shift left
		{
			ps32slot[numberslot]->pan(-1, 0);
			break;
		}
	case 77: // [right] - shift right
		{
			ps32slot[numberslot]->pan(1, 0);
			break;
		}
	case 80: // [down] - shift down
		{
			ps32slot[numberslot]->pan(0, -1);
			break;
		}
	case 82: // [ins] - exit
		{
			menu = 0;
			submenu = 0;
			break;
		}
	case 135: // [shift]+[F11]
	case 136: // [shift]+[F12]
		{
			numberslot = keyin2 - 125;
			break;
		}
	default:
		{
			noredisplay = 1;
			break;
		}
	} //keyin2 switch, menu90 key224

}

void Interface::menu500key224functions(StaticMDN * ps32slot[12])
{
	int keyin2;
	while (!_kbhit()) {}
	keyin2 = _getch();
	switch (keyin2)
	{
	case 75: // left
		{
			submenu--;
			if (submenu < 0)
				submenu = 2;
			break;
		}
	case 77: // right
		{
			submenu++;
			if (submenu > 2)
				submenu = 0;
			break;
		}
	default:
		{
			noredisplay = 1;
			break;
		}
	} // keyin2 switch
}

void Interface::menu600key224functions(StaticMDN * ps32slot[12])
{
	int keyin2;
	while (!_kbhit()) {}
	keyin2 = _getch();
	switch (keyin2)
	{
	case 75: // left
		{
			submenu--;
			if (submenu < 0)
				submenu = 3;
			break;
		}
	case 77: // right
		{
			submenu++;
			if (submenu > 3)
				submenu = 0;
			break;
		}
	default:
		{
			noredisplay = 1;
			break;
		}
	} // keyin2 switch
}

void Interface::fletch(void)
{
	switch (inputmode)
	{
	case (0): //right
		{
			strcpy(inputarrow, "->\0");
			break;
		}
	case (1): //up-right
		{
			strcpy(inputarrow, "/'\0");
			break;
		}
	case (2): //up
		{
			strcpy(inputarrow, "/\\\0");
			break;
		}
	case (3): //up-left
		{
			strcpy(inputarrow, "'\\\0");
			break;
		}
	case (4): //left
		{
			strcpy(inputarrow, "<-\0");
			break;
		}
	case (5): //down-left
		{
			strcpy(inputarrow, "./\0");
			break;
		}
	case (6): //down
		{
			strcpy(inputarrow, "\\/\0");
			break;
		}
	case (7): //down-right
		{
			strcpy(inputarrow, "\\.\0");
			break;
		}
	case (8): //no movement
		{
			strcpy(inputarrow, "><\0");
			break;
		}
	}
}

void Interface::entitle(void)
{
	switch (menu)
	{
	case 0: // main menu
	case 10: // help0
	case 11: // help1
	case 12: // help2
		{
			strcpy(title, "MAIN MENU      \0");
			break;
		}
	case 50: // add s32
		{
			strcpy(title, "ADD S32");
			break;
		}
	case 60: // subtract s32
		{
			strcpy(title, "SUBTRACT S32");
			break;
		}
	case 70: // multiply s32
		{
			strcpy(title, "MULTIPLY S32");
			break;
		}
	case 80: // divide s32
		{
			strcpy(title, "DIVIDE S32");
			break;
		}
	case 90: // shift mode
		{
			strcpy(title, "SHIFT MODE");
			break;
		}
	case 500: // positive scroll menu [+]
		{
			strcpy(title, "ADDITION MENU");
			break;
		}
	case 600: // negative scroll menu [-]
		{
			strcpy(title, "SUBTRACT MENU");
			break;
		}
	case 700: // multiply scroll menu [-]
		{
			strcpy(title, "MULTIPLY MENU");
			break;
		}
	case 1000: //debugging
		{
			strcpy(title, "DETAILS");
			break;
		}
	}
}

void Interface::displaymenu(void)
{
	switch (menu)
	{
	case 0: //Standard menu
		{
			printf(" [F1]  [F2]  [F3]  [F4]  [F5]  [F6]  [F7]  [F8]  [F9]  [F10] [F11] [F12]\n");
			printf(" HELP  ZERO   CO   MAG   +s32  -s32  xs32  /s32   %s   SAVE  LOAD  QUIT\n", inputarrow);
			break;
		}
	case 10: //Help0 - standard menu, different display
		{
			printf(" [Shift]+[F1-F12] [Ctrl]+[F1-F12] [Alt]+[Arrow]/[Ctrl]+[Keypad] [Ctrl]+[Enter]\n");
			printf(" Switch to number  Copy to number     Change input direction    Carryover All\n");
			break;
		}
	case 11: //Help1 - standard menu, different display
		{
			printf("   [Ins]     [+]/[-]/[*]/[/]  [[]  []]  [Ctrl]+[Del]/[Ctrl]+[Bksp]  [Esc] \n");
			printf(" Shift mode    Operations     X-CO Y-CO         Zero s32             Quit \n");
			break;
		}
	case 12: //Help2 - standard menu, different display
		{
			printf(" [0-9]/[A-V]  MOVEMENT: [Arrows]  [Tab]  [PgUp]  [Home] [Ctrl]+[Home]  \n");
			printf(" Enter number           [Ctrl]+[Arrows]  [PgDn]  [End] \n");
			break;
		}
	case 50: //Add S32 menu
	case 60: //Subtract S32 menu
	case 70: //Multiply S32 menu
	case 80: //Divide S32 menu
		{
			printf ("[%i]",tempnumberslot + 1);
			if (menu == 50)
				printf (" ADD ");
			else if (menu == 60)
				printf (" SUBTRACT ");
			else if (menu == 70)
				printf (" MULTIPLY ");
			else if (menu == 80)
				printf (" DIVIDE ");
			printf("WHAT?  [ESC]-Cancel  [F1-F12]-Select  [SHIFT]+[F1-F12]-View \n");
			switch (submenu)
			{
			case 0: // Add S32, Cancel
				{
					printf("*[Cancel]* [1]  [2]  [3]  [4]  [5]  [6]  [7]  [8]  [9]  [10]  [11]  [12]\n");
					break;
				}
			case 1: // Add S32, Slot1
				{
					printf(" [Cancel] *[1]* [2]  [3]  [4]  [5]  [6]  [7]  [8]  [9]  [10]  [11]  [12]\n");
					break;
				}
			case 2: // Add S32, Slot2
				{
					printf(" [Cancel]  [1] *[2]* [3]  [4]  [5]  [6]  [7]  [8]  [9]  [10]  [11]  [12]\n");
					break;
				}
			case 3: // Add S32, Slot3
				{
					printf(" [Cancel]  [1]  [2] *[3]* [4]  [5]  [6]  [7]  [8]  [9]  [10]  [11]  [12]\n");
					break;
				}
			case 4: // Add S32, Slot4
				{
					printf(" [Cancel]  [1]  [2]  [3] *[4]* [5]  [6]  [7]  [8]  [9]  [10]  [11]  [12]\n");
					break;
				}
			case 5: // Add S32, Slot5
				{
					printf(" [Cancel]  [1]  [2]  [3]  [4] *[5]* [6]  [7]  [8]  [9]  [10]  [11]  [12]\n");
					break;
				}
			case 6: // Add S32, Slot6
				{
					printf(" [Cancel]  [1]  [2]  [3]  [4]  [5] *[6]* [7]  [8]  [9]  [10]  [11]  [12]\n");
					break;
				}
			case 7: // Add S32, Slot7
				{
					printf(" [Cancel]  [1]  [2]  [3]  [4]  [5]  [6] *[7]* [8]  [9]  [10]  [11]  [12]\n");
					break;
				}
			case 8: // Add S32, Slot8
				{
					printf(" [Cancel]  [1]  [2]  [3]  [4]  [5]  [6]  [7] *[8]* [9]  [10]  [11]  [12]\n");
					break;
				}
			case 9: // Add S32, Slot9
				{
					printf(" [Cancel]  [1]  [2]  [3]  [4]  [5]  [6]  [7]  [8] *[9]* [10]  [11]  [12]\n");
					break;
				}
			case 10: // Add S32, Slot10
				{
					printf(" [Cancel]  [1]  [2]  [3]  [4]  [5]  [6]  [7]  [8]  [9] *[10]* [11]  [12]\n");
					break;
				}
			case 11: // Add S32, Slot11
				{
					printf(" [Cancel]  [1]  [2]  [3]  [4]  [5]  [6]  [7]  [8]  [9]  [10] *[11]* [12]\n");
					break;
				}
			case 12: // Add S32, Slot12
				{
					printf(" [Cancel]  [1]  [2]  [3]  [4]  [5]  [6]  [7]  [8]  [9]  [10]  [11] *[12]*\n");
					break;
				}
			}
			break;
		}
	case 90: //Shift mode
		{
			printf(" SHIFT MODE:  [Arrows]   [Shift]+[F1-F12]  [Esc]/[Ins] \n");
			printf("             Shift s32   Switch to number  Regular mode \n");
			break;
		}
	case 500: // Positive scroll [+]
		{
			switch(submenu)
			{
			case 0: // cancel
				{
					printf(" ADDITION MENU: *[ESC]*     [+]       [+s32] \n");
					printf("                *Cancel*  Add cell   Add s32  \n");
					break;
				}
			case 1: // add cell
				{
					printf(" ADDITION MENU:  [ESC]     *[+]*      [+s32] \n");
					printf("                 Cancel  *Add cell*  Add s32  \n");
					break;
				}
			case 2: // add s32
				{
					printf(" ADDITION MENU:  [ESC]      [+]      *[+s32]*\n");
					printf("                 Cancel   Add cell  *Add s32* \n");
					break;
				}
			}
			break;
		}
		case 600: // Negative scroll [-]
		{
			switch(submenu)
			{
			case 0: // cancel
				{
					printf(" SUBTRACT MENU: *[ESC]*      [-]        [-all]      [-s32] \n");
					printf("                *Cancel*  Subtr cell   Negate all  Subtr s32  \n");
					break;
				}
			case 1: // subtract cell
				{
					printf(" SUBTRACT MENU:  [ESC]      *[-]*       [-all]      [-s32] \n");
					printf("                 Cancel  *Subtr cell*  Negate all  Subtr s32  \n");
					break;
				}
			case 2: // negate
				{
					printf(" SUBTRACT MENU:  [ESC]       [-]       *[-all]*     [-s32] \n");
					printf("                 Cancel   Subtr cell  *Negate all* Subtr s32  \n");
					break;
				}
			case 3: // subtract s32
				{
					printf(" SUBTRACT MENU:  [ESC]       [-]        [-all]     *[-s32]*\n");
					printf("                 Cancel   Subtr cell   Negate all *Subtr s32* \n");
					break;
				}
			} // menu 600, submenu switch
			break; // menu 500
		}
	case 700: // Positive scroll [+]
		{
			switch(submenu)
			{
			case 0: // cancel
				{
					printf(" MULTIPLY MENU: *[ESC]*     [x]       [xs32] \n");
					printf("                *Cancel*  x Scalar    x s32  \n");
					break;
				}
			case 1: // scalar multiply
				{
					printf(" MULTIPLY MENU:  [ESC]     *[x]*      [xs32] \n");
					printf("                 Cancel  *x Scalar*   x s32  \n");
					break;
				}
			case 2: // multiply s32
				{
					printf(" MULTIPLY MENU:  [ESC]      [x]      *[xs32]*\n");
					printf("                 Cancel   x Scalar   *x s32* \n");
					break;
				}
			} // submenu switch, menu500
			break;
		}
	case 1000: //debug
		{	//This menu is displayed under do key functions for F4
			break;
		}
	} // menu switch
}

void Interface::movecursor(int direction, bool entry)
{
	/*    direction:
           3  2  1
            \ | /
           4- 8 -0
            / | \
           5  6  7
      entry: if true, cursor will visit every cell
	  if false, cursor will repeat same line
	    ie: (0, true) would describe a reading motion
	    left to right, top to bottom.
	    (0, false) would describe only left to right
		repeating.
	 */
	switch (direction)
	{
	case 0: //right
		{
			cursorx++;
			if (cursorx > maxX)
			{
				cursorx = minX;
				if (entry)
					this->movecursor(6, false);
			}
			break;
		}
	case 1: //up-right
		{
			this->movecursor(0, false);
			this->movecursor(2, false);
			break;
		}
	case 2: //up
		{
			cursory++;
			if (cursory > rowstart)
			{
				rowstart = cursory;
				rowfinish = rowstart - viewsize;
			}
			if (cursory > maxY)
			{
				cursory = minY;
				rowstart = minY + viewsize;
				rowfinish = minY;
				if (entry)
					this->movecursor(4, false);
			}
			break;
		}
	case 3: //up-left
		{
			this->movecursor(2, false);
			this->movecursor(4, false);
			break;
		}
	case 4: //left
		{
			cursorx--;
			if (cursorx < minX)
			{
				cursorx = maxX;
				if (entry)
					this->movecursor(2, false);
			}
			break;
		}
	case 5: //down-left
		{
			this->movecursor(4, false);
			this->movecursor(6, false);
			break;
		}
	case 6: //down
		{
			cursory--;
			if (cursory < rowfinish)
			{
				rowfinish = cursory;
				rowstart = rowfinish + viewsize;
			}
			if (cursory < minY)
			{
				cursory = maxY;
				rowstart = cursory;
				rowfinish = rowstart - viewsize;
				if (entry)
					this->movecursor(0, false);
			}
			break;
		}
	case 7: //down-right
		{
			this->movecursor(0, false);
			this->movecursor(6, false);
			break;
		}
	}
}

int Interface::confirm(void)
{
	int out = 0, temp = 0;
	while (temp == 0)
	{
		while (!_kbhit()) {}
		temp = _getch();
		switch (temp)
		{
		case 13: //[enter]
		case 89: //[Y]
		case 121://[y]
			{
				out = 1;
				break;
			}
		case 27: //[esc]
		case 78: //[N]
		case 110://[n]
			{
				out = 0; // redundant
				break;
			}
		default:
			{
				temp = 0;
				break;
			}
		}
	}
	return out;
}

void Interface::execute506070(StaticMDN * ps32slot[12])
{
	printf("Calculating... please wait...\n");
	if (submenu == 0)
		menu = 0;
	else if (menu == 50) // add s32
	{
		ps32slot[tempnumberslot]->addStaticMDN(*ps32slot[submenu - 1]);
		numberslot = tempnumberslot;
		menu = submenu = 0;
	}
	else if (menu == 60) // subtract s32
	{
		ps32slot[tempnumberslot]->scalarmultiply(-1);
		ps32slot[tempnumberslot]->addStaticMDN(*ps32slot[submenu - 1]);
		ps32slot[tempnumberslot]->scalarmultiply(-1);
		numberslot = tempnumberslot;
		menu = submenu = 0;
	}
	else if (menu == 70) // multiply s32
	{
		ps32slot[tempnumberslot]->multiplyStaticMDN(*ps32slot[submenu - 1]);
		numberslot = tempnumberslot;
		menu = submenu = 0;
	}
	else if (menu == 80) // divide s32
	{
		int maxitterations, leftdivide, fails = 0;
		strcpy(message, "Itterations? [100]");
		this->displayall(ps32slot);
		scanf( "%i", &maxitterations);
		if (maxitterations == 0)
			maxitterations = 100;
		printf( "Left divide (Y/N)? [y]" );
		leftdivide = this->confirm();
		fails = ps32slot[tempnumberslot]->divideintoStaticMDN(maxitterations,
			leftdivide, *ps32slot[submenu - 1], cursorx, cursory);
		if (fails == -1)
			strcpy(message, "Divisor not found within specified itterations");
		else if (fails == -2)
			strcpy(message, "Division by zero");
		numberslot = tempnumberslot;
		menu = submenu = 0;
	}
}

void Interface::save( StaticMDN * ps32slot[12] )
{
	char filename[80];
	FILE *out;
	strcpy(message, "Save to what file?");
	this->displayall(ps32slot);
	scanf( "%s", &filename);
	if ((out = fopen(filename, "w")) == NULL)
		strcpy(message, "File open error!");
	else
	{
		ps32slot[numberslot]->save(out);
		fclose(out);
		strcpy(message, "Save successful");
	}
}

void Interface::load( StaticMDN * ps32slot[12] )
{
	int checkbase, feedback, base;
	base = ps32slot[numberslot]->getbase();
	StaticMDN s32temp(base);
	char filename[80];
	FILE *in;
	strcpy(message, "Load from what file?");
	this->displayall(ps32slot);
	scanf( "%s", &filename);
	if ((in = fopen(filename, "r")) == NULL)
		strcpy(message, "File open error!");
	else
	{
		fscanf(in, "%i\n", &checkbase);
		if (base != checkbase)
		{
			strcpy(message, "Base incorrect!");
		}
		else
		{
			rewind(in);
			feedback = s32temp.load(in);
			if (feedback == 1)
				strcpy(message, "File format error!");
			else
			{
				*ps32slot[numberslot] = s32temp;
				strcpy(message, "Load successful");
			}
		}
		fclose(in);
	}

}