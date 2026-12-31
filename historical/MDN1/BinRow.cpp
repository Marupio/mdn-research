#include <limits.h>
//#include <iostream.h>
//#include <stdio.h>
#include "BinRow.h"

BinRow::BinRow()
{
	CellBit = 0;
}

BinRow::BinRow(int in0, int in1, int in2, int in3, int in4, int in5,
					int in6, int in7)
{
	int cell[8];
	cell[0] = in0;
	cell[1] = in1;
	cell[2] = in2;
	cell[3] = in3;
	cell[4] = in4;
	cell[5] = in5;
	cell[6] = in6;
	cell[7] = in7;
	this->putcell(cell);
}

BinRow::BinRow(int cell[8])
{
	this->putcell(cell);
}

void BinRow::putcell(int cell[8])
{
	unsigned short int temp[8];
	unsigned int signpreserve, count;
	
	for (count = 0; count < 8; count++) // Makes 16 bit int into 6 bit
	{
		signpreserve = cell[count]; // Cast into unsigned
		temp[count] = (signpreserve & 1) | ((signpreserve & (INT_MAX + 1)) >> 30); //truncate, preserve sign
	}
	CellBit = (temp[0] << 14) | (temp[1] << 12) | (temp[2] << 10) | (temp[3] << 8) | (temp[4] << 6) | (temp[5] << 4) | (temp[6] << 2) | temp[7];
}

void BinRow::putcell(int x, int newval)
{
	unsigned short int temp;
	unsigned int signpreserve, allbut;

	signpreserve = newval; // Cast into unsigned
	temp = (signpreserve & 31) | ((signpreserve & (INT_MAX + 1)) >> 30); //truncate, preserve sign
	allbut = 65535 - (3 << (2 * (7 - x)));
	// allbut is the max val of a ushort, less the 2 bits where newval will go
	// avoids the need for conditionals
	CellBit = (CellBit & allbut) | (temp << (2 * (7 - x)));

}

void BinRow::putcell(int in0, int in1, int in2, int in3, int in4, int in5,
			int in6, int in7)
{
	int cell[8];
	cell[0] = in0;
	cell[1] = in1;
	cell[2] = in2;
	cell[3] = in3;
	cell[4] = in4;
	cell[5] = in5;
	cell[6] = in6;
	cell[7] = in7;
	this->putcell(cell);
}

int BinRow::getcell(int x)
{
	unsigned short int signpreserve, value;
	short temp;
	int outval;
	signpreserve = CellBit & (2 << (2 * (7 - x)));
	value = CellBit & (1 << (2 * (7 - x)));
	temp = ((signpreserve | value) << (2 * x));
	temp = temp >> 14;
	outval = temp;
	return outval;
}

void BinRow::getcell(int cell[8])
{
	unsigned short int signpreserve, value;
	short temp;
	int count;
	for (count=0; count < 8; count++)
	{
		signpreserve = CellBit & (2 << (2 * (7 - count)));
		value = CellBit & (1 << (2 * (7 - count)));
		temp = ((signpreserve | value) << (2 * count));
		temp = temp >> 14;
		cell[count] = temp;
	}
}
/*
void CellRow::getcell(OverRow &orOut)
{
	short int col;
	for (col = 0; col < 8; col++)
	{
		orOut.putcell(col, this->getcell(col));
	}
}
*/
void BinRow::addcell(int x, int value, int &carryright, OverRow &orCarryOverTop)
{
	int addme, rem, n, sum;
	orCarryOverTop.zero();
	while (x < 8)
	{
		addme = this->getcell(x);
		sum = addme + value;
		n = sum / 2; // 2 = base
		rem = sum % 2;
		this->putcell(x, rem);
		orCarryOverTop.putcell(x, n);
		if (n == 0)
			x = 8;
		else
		{
			value = n;
			x++;
		}
	}
	carryright = n;
}

void BinRow::addrow(int x, OverRow &orAddRow, int &carryright, OverRow &orCarryOverTop)
{
	int index, addme, rem, n, sum, lastn, value;
	lastn = 0;
	for (index = x; index < 8; index++)
	{
		addme = this->getcell(index);
		value = orAddRow.getcell(index);
		sum = addme + value + lastn;
		n = sum / 2;
		rem = sum % 2; // 2 = base
		this->putcell(index, rem);
		orCarryOverTop.putcell(index, n);
		lastn = n;
	}
	carryright = n;
}

void BinRow::zero()
{
	CellBit = 0;
}

void BinRow::display(int start, int end, int cursorx, int linex, char linetype)
{
	int cell[8], count;
	char prefix, postfix;
	this->getcell(cell);
	for (count = 0; count < 8; count++)
	{
		if (count == linex) && (linetype !=0) //Seperator goes before linex position
			printf("%c", linetype); //Either 179:| or 186:||
		if (count == cursorx)
			if (cell[count] < 0)
				prefix = 197; // [ box draw + ]
			else
				prefix = 179; // [ box draw | ]
		else
			if (cell[count] < 0)
				prefix = 196; // [box draw - ]
			else
				prefix = 32; // [space]
		postfix = cell[count] * cell[count] + 48; // ascii 0 or 1
		printf("%c%c", prefix, postfix);
	}
}

/*
void CellRow::write( FILE * out)
{
	int cell[8], count;
	this->getcell(cell);
	for (count = 0; count < 8; count++)
		if ((cell[count] < 10) && (cell[count] > -10))
			fprintf( out, "% i", cell[count]);
		else if (cell[count] < 0)
			fprintf( out, "-%c", 55 - cell[count] );
		else
			fprintf( out, " %c", 55 + cell[count]);
}

int CellRow::read(FILE * in)
{
	int cell[8], count, tempch1, tempch2, negative = 0, putvalue;
	//this->getcell(cell);
	for (count = 0; count < 8; count++)
	{
		tempch1 = getc(in); // lead character must be [ ] or [-]
		if ((tempch1 != 32) && (tempch1 != 45))
			return 1;
		else if (tempch1 == 45)
			negative = 1;
		tempch2 = getc(in); // second char 0-9 or A-V
		switch (tempch2)
		{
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
				if (tempch2 < 58)
					putvalue = tempch2 - 48;
				if ((tempch2 < 87) && (tempch2 > 64))
					putvalue = tempch2 - 55;
				else if (tempch2 > 96)
					putvalue = tempch2 - 87;
				putvalue = putvalue - (2 * negative * putvalue);
				cell[count] = putvalue;
				break;
			}
		default: // Not correct format
			{
				return 1;
				break;
			}
		} // switch (tempch2)
	} //for (count = 0; count < 8; count++)
	this->putcell(cell);
	return 0;
}

int CellRow::operator== (CellRow &crIn)
{
	int count, cellthis[8], cellthat[8], out = 1;
	this->getcell(cellthis);
	crIn.getcell(cellthat);
	for (count = 0; count < 8; count++)
	{
		if (cellthis[count] != cellthat[count])
		{
			out = 0;
		}
	}
	return out;
}

int CellRow::operator!= (CellRow &crIn)
{
	int count, cellthis[8], cellthat[8], out = 0;
	this->getcell(cellthis);
	crIn.getcell(cellthat);
	for (count = 0; count < 8; count++)
	{
		if (cellthis[count] != cellthat[count])
		{
			out = 1;
		}
	}
	return out;
}
*/