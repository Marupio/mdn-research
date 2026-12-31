#include "CellBlock.h"

//Constructors / destructors
CellBlock::CellBlock(int newbase)
{
	base = newbase;
}	

CellBlock::CellBlock()
{
	base = 10;
}

//Properties
int CellBlock::getbase()
{
	return base;
}

void CellBlock::setbase(int newbase)
{
	base = newbase;
}

//Reading / editting
int CellBlock::getcell(int x, int y)
{
	int out;
	out = crRows[y].getcell(x);
	return out;
}

void CellBlock::putcell(int x, int y, int NewVal)
{
	crRows[y].putcell(x, NewVal);
}

void CellBlock::getrow(int y, CellRow & crOut)
{
	crOut = crRows[y];
}
void CellBlock::getrow(int y, OverRow & orOut)
{
	orOut = crRows[y]; //using overloaded = in OverRow
}

void CellBlock::getrow(int y, int out[8])
{
	crRows[y].getcell(out);
}

void CellBlock::putrow(int y, CellRow &crIn)
{
	crRows[y] = crIn;
}

void CellBlock::putrow(int y, OverRow & orIn)
{
	int count;
	for (count = 0; count < 8; count++)
		crRows[y].putcell(count, orIn.getcell(count));
}	

void CellBlock::putrow(int y, int in[8])
{
	int count;
	for (count = 0; count < 8; count++)
		crRows[y].putcell(count, in[count]);
}

void CellBlock::getcol(int x, CellRow & crOut)
{
	int count, cells[8];
	for(count = 0; count < 8; count++)
		cells[count] = crRows[count].getcell(x);
	crOut.putcell(cells);
}

void CellBlock::getcol(int x, OverRow & orOut)
{
	int count;
	int cells[8];
	for(count = 0; count < 8; count++)
		cells[count] = crRows[count].getcell(x);
	orOut.putcell(cells);
}

void CellBlock::getcol(int x, int out[8])
{
	int count;
	for(count = 0; count < 8; count++)
		out[count] = crRows[count].getcell(x);
}

void CellBlock::putcol(int x, CellRow &crIn)
{
	int count;
	for(count = 0; count < 8; count++)
	{
		crRows[count].putcell(x, crIn.getcell(count));
	}
}

void CellBlock::putcol(int x, OverRow & orIn)
{
	int count;
	for(count = 0; count < 8; count++)
	{
		crRows[count].putcell(x, orIn.getcell(count));
	}
}

void CellBlock::putcol(int x, int in[8])
{
	int count;
	for(count = 0; count < 8; count++)
	{
		crRows[count].putcell(x, in[count]);
	}
}

void CellBlock::zero()
{
	int count;
	for (count = 0; count < 8; count++)
		crRows[count].zero();
}

void CellBlock::display()
{
	int count;
	for(count = 7; count > -1; count--)
	{
		crRows[count].display(-1);
		//cout << endl;
		printf("\n");
	}
}

void CellBlock::displayrow(int y, int cursorx)
{
	crRows[y].display(cursorx);
}

void CellBlock::writerow(int row, FILE * out)
{
	crRows[row].write(out);
}

int CellBlock::readrow(int row, FILE * in)
{
	int out;
	out = crRows[row].read(in);
	return out;
}

//Ancilliary functions
int CellBlock::findcolmax(int x)
{
	int out, temp = 0, count = 8;

	while ((temp == 0) && (count > 0))
	{
		count--;
		temp = crRows[count].getcell(x);
	}
	if (temp==0) count--;
	out = count;
	return out;
}

int CellBlock::findcolmin(int x)
{
	int temp = 0, count = -1;

	while ((temp == 0) && (count < 7))
	{
		count++;
		temp = crRows[count].getcell(x);
	}
	if (temp==0) count++;
	return count;
}

int CellBlock::findcolhead(int x)
{
	int temp;
	temp = this->findcolmax(x);
	if (temp == -1) return 0;
	else return crRows[temp].getcell(x);
}

int CellBlock::findrowmax(int y)
{
	int temp = 0, count = 8;

	while ((temp == 0) && (count > 0))
	{
		count--;
		temp = crRows[y].getcell(count);
	}
	if (temp==0) count--;
	return count;
}

int CellBlock::findrowmin(int y)
{
	int temp = 0, count = -1;

	while ((temp == 0) && (count < 7))
	{
		count++;
		temp = crRows[y].getcell(count);
	}
	if (temp==0) count++;
	return count;
}

int CellBlock::findrowhead(int y)
{
	int temp;
	temp = this->findrowmax(y);
	if (temp == -1) return 0;
	else return crRows[y].getcell(temp);
}

//Shifting operations - directly affect the cell block
void CellBlock::shiftright(CellRow &crInOut)
{
	int col, row, curval, lastval, temprow[8];
	for (col=0; col < 8; col++)
	{
		crRows[col].getcell(temprow);
		lastval = crInOut.getcell(col);

		for (row = 0; row < 8; row++)
		{
			curval = temprow[row];
			temprow[row] = lastval;
			lastval = curval;
		}
		crInOut.putcell(col, lastval);
		crRows[col].putcell(temprow);
	}
}

void CellBlock::shiftleft(CellRow &crInOut)
{
	int col, row, curval, lastval, temprow[8];
	for (col = 0; col < 8; col++)
	{
		crRows[col].getcell(temprow);
		lastval = crInOut.getcell(col);

		for (row = 7; row > -1; row--)
		{
			curval = temprow[row];
			temprow[row] = lastval;
			lastval = curval;
		}
		crInOut.putcell(col, lastval);
		crRows[col].putcell(temprow);
	}
}

void CellBlock::shiftup(CellRow &crInOut)
{
	int col;
	CellRow crLast, crCur;

	crLast = crInOut;
	for (col = 0; col < 8; col++)
	{
		crCur = crRows[col];
		crRows[col] = crLast;
		crLast = crCur;		
	}
	crInOut = crLast;
}

void CellBlock::shiftdown(CellRow &crInOut)
{
	int col;
	CellRow crLast, crCur;

	crLast = crInOut;
	for (col = 7; col > -1; col--)
	{
		crCur = crRows[col];
		crRows[col] = crLast;
		crLast = crCur;		
	}
	crInOut = crLast;
}

//void pan(int xmove, int ymove) //Shifts in zeros

//Direct operations - operations that change the object
void CellBlock::addcell(int x, int y, int value, OverRow &orCarryOverRight, OverRow &orCarryOverTop)
{
	int tempcell, n;
	int rem, temp2, temp[8];
	tempcell = crRows[y].getcell(x); //cast to int
	tempcell += value;
	n = tempcell / base;
	rem = tempcell % base; //cast back to short

	if (x == 7)
	{
		printf("(%d,%d) adding %d, rem=%d, n=%d\n",x,y,value,rem,n);
		orCarryOverTop.getcell(temp);
		printf("orRightTop: \n%d, %d, %d, %d, %d, %d, %d, %d\n", temp[0], temp[1], temp[2], temp[3], temp[4], temp[5], temp[6], temp[7]);
		this->display();
		orCarryOverRight.getcell(temp);
		printf("orRightCarry: \n%d, %d, %d, %d, %d, %d, %d, %d\n", temp[0], temp[1], temp[2], temp[3], temp[4], temp[5], temp[6], temp[7]);
		printf("--------------------------------\n");
		temp2 = _getch();
	}

	if (n != 0)
	{
		crRows[y].putcell(x, rem);
		if (y < 7)
			this->addcell(x, y + 1, n, orCarryOverRight, orCarryOverTop);
		else
			orCarryOverTop.putcell(x, n);
		if (x < 7)
			this->addcell(x + 1, y, n, orCarryOverRight, orCarryOverTop);
		else
			orCarryOverRight.putcell(y, n);
	}
	else
		crRows[y].putcell(x, tempcell);
}

void CellBlock::addrow(int xoffset, int y, OverRow & orValue, OverRow &orCarryOverRight, OverRow &orCarryOverTop)
{ //xoffset not yet implemented
	int col;
	int value;
	OverRow orTempRight, orTempTop;
	for (col = 0; col < 8; col++)
	{
		orTempRight.zero();
		orTempTop.zero();
		value = orValue.getcell(col);
		this->addcell(col, y, value, orTempRight, orTempTop);
		orCarryOverRight = orCarryOverRight + orTempRight;
		orCarryOverTop = orCarryOverTop + orTempTop;
	}
}

void CellBlock::addcol(int x, int yoffset, OverRow &orValue, OverRow &orCarryOverRight, OverRow &orCarryOverTop)
{ //yoffset not yet implemented
	int row;
	int value;
	OverRow orTempRight, orTempTop;
	for (row = 0; row < 8; row++)
	{
		orTempRight.zero();
		orTempTop.zero();
		value = orValue.getcell(row);
		this->addcell(x, row, value, orTempRight, orTempTop);
		orCarryOverRight = orCarryOverRight + orTempRight;
		orCarryOverTop = orCarryOverTop + orTempTop;
	}
}

void CellBlock::addblock(int xoffset, int yoffset, CellBlock &cbValue, OverRow &orCarryOverRight, OverRow &orCarryOverTop)
{
	OverRow orValue, orTempTop, orTempRight;
	CellRow crTemp;
	int row;
	for (row = 0; row < 8; row++)
	{
		cbValue.getrow(row, crTemp);
		orValue.putcell(crTemp);
		this->addrow(xoffset, row, orValue, orTempRight, orTempTop);
		orCarryOverRight = orCarryOverRight + orTempRight;
		orCarryOverTop = orCarryOverTop + orTempTop;
	}
}

void CellBlock::scalarmultiply(int value, OverRow &orCarryOverRight, OverRow &orCarryOverTop)
{
	int row, col;
	int newvalue, oldvalue;
	OverRow orTempRight, orTempTop;
	for (row = 0; row < 8; row++)
	{
		for (col = 0; col < 8; col++)
		{
			oldvalue = crRows[row].getcell(col);
			newvalue = oldvalue * (value - 1);  //-1 so we can do an addcell without setting cell to zero
			this->addcell(col, row, newvalue, orTempRight, orTempTop);
			orCarryOverRight = orCarryOverRight + orTempRight;
			orCarryOverTop = orCarryOverTop + orTempTop;
			orTempRight.zero();
			orTempTop.zero();
		}
	}
}

//void CellBlock::multiplycell(int x, int y, int value, OverRow &orCarryOverRight, OverRow &orCarryOverTop)
//void CellBlock::multiplyrow(int xoffset, int y, , OverRow &orCarryOverRight, OverRow &orCarryOverTop)
//void CellBlock::multiplycol(int x, int yoffset, , OverRow &orCarryOverRight, OverRow &orCarryOverTop)
//void CellBlock::multiplyblock(int xoffset, int yoffset, CellBlock &cbValue, OverRow &orCarryOverRight, OverRow &orCarryOverTop)
//Multiply operations handled by block parent

//Indirect operations - operations that return changed objects
	//All operator overloads
