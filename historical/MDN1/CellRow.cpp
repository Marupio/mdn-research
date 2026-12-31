#include <limits.h>
#include <iostream.h>
#include <stdio.h>
#include "CellRow.h"

CellRow::CellRow()
{
	CellBit[0] = CellBit[1] = CellBit[2] = 0;
}

CellRow::CellRow(int in0, int in1, int in2, int in3, int in4, int in5,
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

CellRow::CellRow(int cell[8])
{
	this->putcell(cell);
/*
	unsigned short int temp[8], count;
	
	for (count = 0; count < 8; count++) // Makes 16 bit int into 6 bit
	{
		temp[count] = cell[count]; //Cast into unsigned
		temp[count] = (temp[count] & 31) | ((temp[count] & 32768) >> 10);
	}
	CellBit[0] = (temp[0] << 10) | (temp[1] << 4) | (temp[2] >> 2);
	CellBit[1] = (temp[2] << 14) | (temp[3] << 8) | (temp[4] << 2) | (temp[5] >> 4);
	CellBit[2] = (temp[5] << 12) | (temp[6] << 6) | temp[7];
*/
}

void CellRow::putcell(int cell[8])
{
	unsigned short int temp[8];
	unsigned int signpreserve, count;
	
	for (count = 0; count < 8; count++) // Makes 16 bit int into 6 bit
	{
		signpreserve = cell[count]; // Cast into unsigned
		temp[count] = (signpreserve & 31) | ((signpreserve & (INT_MAX + 1)) >> 26); //truncate, preserve sign
		//temp[count] = cell[count]; //Cast into short unsigned
		//temp[count] = (temp[count] & 31) | ((temp[count] & 32768) >> 10); //truncate, preserve sign
	}
	CellBit[0] = (temp[0] << 10) | (temp[1] << 4) | (temp[2] >> 2);
	CellBit[1] = (temp[2] << 14) | (temp[3] << 8) | (temp[4] << 2) | (temp[5] >> 4);
	CellBit[2] = (temp[5] << 12) | (temp[6] << 6) | temp[7];
}

void CellRow::putcell(int x, int newval)
{
	unsigned short int temp;
	unsigned int signpreserve;

	signpreserve = newval; // Cast into unsigned
	temp = (signpreserve & 31) | ((signpreserve & (INT_MAX + 1)) >> 26); //truncate, preserve sign
	//temp = newval;	//cast to unsigned short
	//temp = (temp & 31) | ((temp & 32768) >> 10); //truncate, preserve sign
	
	switch (x)
	{
		case 0:
			CellBit[0] = (CellBit[0] & 1023) | (temp << 10);
			break;

		case 1:
			CellBit[0] = (CellBit[0] & 64527) | (temp << 4);
			break;

		case 2:
			CellBit[0] = (CellBit[0] & 65520) | (temp >> 2);
			CellBit[1] = (CellBit[1] & 16383) | (temp << 14);
			break;

		case 3:
			CellBit[1] = (CellBit[1] & 49407) | (temp << 8);
			break;

		case 4:
			CellBit[1] = (CellBit[1] & 65283) | (temp << 2);
			break;

		case 5:
			CellBit[1] = (CellBit[1] & 65532) | (temp >> 4);
			CellBit[2] = (CellBit[2] & 4095) | (temp << 12);
			break;

		case 6:
			CellBit[2] = (CellBit[2] & 61503) | (temp << 6);
			break;

		case 7:
			CellBit[2] = (CellBit[2] & 65472) | temp;
			break;

		default:
			//cout << "Trying to put value outside CellRow";
			printf("Trying to put value outside CellRow\n");
			// *** error handling ***
			break;
	}

}

void CellRow::putcell(int in0, int in1, int in2, int in3, int in4, int in5,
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

int CellRow::getcell(int x)
{
	unsigned short int temp;
	short int temp2;
	int out;

	switch (x)
	{
	case 0:
		temp = CellBit[0] & 64512;
		break;

	case 1:
		temp = (CellBit[0] & 1008) << 6;
		break;

	case 2:
		temp = (CellBit[0] << 12) | ((CellBit[1] & 49152) >> 4);
		break;

	case 3:
		temp = (CellBit[1] & 16128) << 2;
		break;

	case 4:
		temp = (CellBit[1] & 252) << 8;
		break;

	case 5:
		temp = ((CellBit[1] & 3) << 14) | (CellBit[2] & 61440) >> 2;
		break;
	
	case 6:
		temp = (CellBit[2] & 4032) << 4;
		break;

	case 7:
		temp = (CellBit[2] & 63) << 10;
		break;

	default:
		//cout << "Trying to read outside CellRow.";
		printf("Trying to read outside CellRow.\n");
		// *** error handling ***
		break;
	}

	temp2 = temp;
	temp2 >>= 10;
	out = temp2;

	return out;
}

void CellRow::getcell(int cell[8])
{
	unsigned short int temp;
	short int temp2;

	//When cell[0] was short int, this used to be:
	//	temp = CellBit[0] & 64512;
	//	cell[0] = temp;
	//	cell[0] >>= 10;

	temp = CellBit[0] & 64512;
	temp2 = temp;
	temp2 >>= 10;
	cell[0] = temp2;
	temp = (CellBit[0] & 1008) << 6;
	temp2 = temp;
	temp2 >>= 10;
	cell[1] = temp2;
	temp = (CellBit[0] << 12) | ((CellBit[1] & 49152) >> 4);
	temp2 = temp;
	temp2 >>= 10;
	cell[2] = temp2;
	temp = (CellBit[1] & 16128) << 2;
	temp2 = temp;
	temp2 >>= 10;
	cell[3] = temp2;
	temp = (CellBit[1] & 252) << 8;
	temp2 = temp;
	temp2 >>= 10;
	cell[4] = temp2;
	temp = ((CellBit[1] & 3) << 14) | (CellBit[2] & 61440) >> 2;
	temp2 = temp;
	temp2 >>= 10;
	cell[5] = temp2;
	temp = (CellBit[2] & 4032) << 4;
	temp2 = temp;
	temp2 >>= 10;
	cell[6] = temp2;
	temp = (CellBit[2] & 63) << 10;
	temp2 = temp;
	temp2 >>= 10;
	cell[7] = temp2;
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
void CellRow::addcell(int x, int value, int base, int &carryright, OverRow &orCarryOverTop)
{
	int addme, rem, n, sum;
	orCarryOverTop.zero();
	while (x < 8)
	{
		addme = this->getcell(x);
		sum = addme + value;
		n = sum / base;
		rem = sum % base;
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

void CellRow::addrow(int x, OverRow &orAddRow, int base, int &carryright, OverRow &orCarryOverTop)
{
	int index, addme, rem, n, sum, lastn, value;
	lastn = 0;
	for (index = x; index < 8; index++)
	{
		addme = this->getcell(index);
		value = orAddRow.getcell(index);
		sum = addme + value + lastn;
		n = sum / base;
		rem = sum % base;
		this->putcell(index, rem);
		orCarryOverTop.putcell(index, n);
		lastn = n;
	}
	carryright = n;
}

void CellRow::zero()
{
	CellBit[0] = CellBit[1] = CellBit[2] = 0;
}

void CellRow::display(int cursorx)
{
	int cell[8], count;
	char prefix, postfix;
	this->getcell(cell);
	for (count = 0; count < 8; count++)
	{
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
		if ((cell[count] < 10) && (cell[count] >= 0))
			postfix = cell[count] + 48; // ascii 0-9
		else if ((cell[count] < 0) && (cell[count] >= -9))
			postfix = 48 - cell[count]; // ascii 0-9
		else if (cell[count] >= 10)
			postfix = cell[count] + 55; // ascii A-V
		else if (cell[count] <= -10)
			postfix = 55 - cell[count]; // ascii A-V
		printf("%c%c", prefix, postfix);
	}

/* old versions
	int cell[8], count;
	this->getcell(cell);
	for (count = 0; count < 8; count++)
	if (count == cursorx)
		printf( "**");
	else
		if ((cell[count] < 10) && (cell[count] > -10))
			printf( "% i", cell[count]);
		else if (cell[count] < 0)
			printf( "-%c", 55 - cell[count] );
		else
			printf(" %c", 55 + cell[count]);
*/
//	printf( "% 3i % 3i % 3i % 3i % 3i % 3i % 3i % 3i ",
//		cell[0], cell[1], cell[2], cell[3],
//		cell[4], cell[5], cell[6], cell[7]);
}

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
