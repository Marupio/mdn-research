#include "OverRow.h"

OverRow::OverRow()
{
	int count;
	for (count = 0; count < 8; count++)
		CellBit[count] = 0;
}

OverRow::OverRow(int CellIn[8])
{
	int count;
	for (count = 0; count < 8; count ++)
		CellBit[count] = CellIn[count];
}

OverRow::OverRow(int in0, int in1, int in2, int in3, int in4
		, int in5, int in6, int in7)
{
	CellBit[0] = in0;
	CellBit[1] = in1;
	CellBit[2] = in2;
	CellBit[3] = in3;
	CellBit[4] = in4;
	CellBit[5] = in5;
	CellBit[6] = in6;
	CellBit[7] = in7;
}

/*OverRow::OverRow(CellRow &crIn)
{
	int count;
	for (count = 0; count < 8; count++)
	{
		CellBit[count] = crIn.getcell(count);
	}
}*/

void OverRow::putcell(int x, int newval)
{
	CellBit[x] = newval;
}

void OverRow::putcell(int CellIn[8])
{
	int count;
	for (count = 0; count < 8; count++)
		CellBit[count] = CellIn[count];
}

void OverRow::putcell(int in0, int in1, int in2, int in3, int in4
		, int in5, int in6, int in7)
{
	CellBit[0] = in0;
	CellBit[1] = in1;
	CellBit[2] = in2;
	CellBit[3] = in3;
	CellBit[4] = in4;
	CellBit[5] = in5;
	CellBit[6] = in6;
	CellBit[7] = in7;
}

/*void OverRow::putcell(CellRow &crIn)
{
	int count;
	for (count = 0; count < 8; count++)
	{
		CellBit[count] = crIn.getcell(count);
	}
}*/

int OverRow::getcell(int x)
{
	return CellBit[x];
}

void OverRow::getcell(int cell[8])
{
	int count;
	for (count = 0; count < 8; count++)
		cell[count] = CellBit[count];
}

void OverRow::zero()
{
	int count;
	for (count = 0; count < 8; count++)
		CellBit[count] = 0;
}

OverRow OverRow::operator+ (OverRow & orIn)
{
	OverRow orOut;
	int count;
	orOut = *this;
	for (count = 0; count < 8; count++)
		orOut.putcell(count, orIn.getcell(count) + orOut.getcell(count));
	return orOut;
}

/*OverRow OverRow::operator= (CellRow & crIn)
{
	int cell[8];
	crIn.getcell(cell);
	this->putcell(cell);
	return *this;
}*/

int OverRow::operator== (OverRow &orIn)
{
	int count, out = 1;
	for (count = 0; count < 8; count++)
	{
		if (CellBit[count] != orIn.getcell(count))
		{
			out = 0;
		}
	}
	return out;
}

int OverRow::operator!= (OverRow &orIn)
{
	int count, out = 0;
	for (count = 0; count < 8; count++)
	{
		if (CellBit[count] != orIn.getcell(count))
		{
			out = 1;
		}
	}
	return out;
}
