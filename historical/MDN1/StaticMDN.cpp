#include "StaticMDN.h"

//Constructors
StaticMDN::StaticMDN()
{
	base = 10;
	maxcx = 15;
	maxcy = 15;
	mincx = -16;
	mincy = -16;
	maxbx = 3;
	maxby = 3;
}

StaticMDN::StaticMDN(int newbase)
{
	int bx, by;
	base = newbase;
	maxcx = 15;
	maxcy = 15;
	mincx = -16;
	mincy = -16;
	maxbx = 3;
	maxby = 3;
	for(bx = 0; bx <= maxbx; bx++)
	{
		for(by = 0; by <= maxby; by++)
		{
			cbBlock[bx][by].setbase(newbase);
		}
	}
}

//Properties
int StaticMDN::getbase()
{
	return base;
}

void StaticMDN::setbase(int newbase)
{
	int bx, by;
	base = newbase;
	for(bx = 0; bx <= maxbx; bx++)
	{
		for(by = 0; by <= maxby; by++)
		{
			cbBlock[bx][by].setbase(newbase);
		}
	}
}

//Reading / Editting
int StaticMDN::getcell(int x, int y)
{
	int bx, by, cx, cy;
	this->convertx(x, bx, cx);
	this->converty(y, by, cy);
	return cbBlock[bx][by].getcell(cx, cy);
}

void StaticMDN::putcell(int x, int y, int NewVal)
{
	int bx, by, cx, cy;
	this->convertx(x, bx, cx);
	this->converty(y, by, cy);
	cbBlock[bx][by].putcell(cx, cy, NewVal);
}

void StaticMDN::getblock(int bx, int by, CellBlock & cbOut)
{
	cbOut = cbBlock[bx][by];
}

void StaticMDN::putblock(int bx, int by, CellBlock & cbIn)
{
	cbBlock[bx][by] = cbIn;
}

void StaticMDN::zero()
{
	int bx, by;
	for (bx = 0; bx <= maxbx; bx++)
	{
		for (by = 0; by <= maxby; by++)
		{
			cbBlock[bx][by].zero();
		}
	}
}

//Ancilliary functions
int StaticMDN::findcolmax(int x)
{
	int by = maxby + 1, cy = -1, bx, cx;
	this->convertx(x, bx, cx);
	while ((cy == -1) && (by > 0))
	{
		by--;
		cy = cbBlock[bx][by].findcolmax(cx);
	}
	if (cy == -1)
		return mincy - 1;
	else
		return this->unconverty(by, cy);
}

int StaticMDN::findcolmin(int x)
{
	int bx, cx, by = -1, cy = 8;
	this->convertx(x, bx, cx);
	while ((by <= maxby) && (cy == 8))
	{
		by++;
		cy = cbBlock[bx][by].findcolmin(cx);
	}
		if (cy == 8)
			return maxcy + 1;
		else
			return this->unconverty(by, cy);
}

int StaticMDN::findcolhead(int x)
{
	int y;
	y = this->findcolmax(x);
	if (y != (mincy - 1))
		return this->getcell(x, y);
	else
		return 0;
}

int StaticMDN::findrowmax(int y)
{
	int bx = maxbx + 1, cx = -1, by, cy;
	this->converty(y, by, cy);
	while ((cx == -1) && (bx > 0))
	{
		bx--;
		cx = cbBlock[bx][by].findrowmax(cy);
	}
	if (cx == -1)
	{
		return mincx - 1;
	}
	else
	{
		return this->unconvertx(bx, cx);
	}
}

int StaticMDN::findrowmin(int y)
{
	int bx = -1, cx = 8, by, cy;
	this->converty(y, by, cy);
	while ((bx <= maxbx) && (cx == 8))
	{
		bx++;
		cx = cbBlock[bx][by].findrowmin(cy);
	}
		if (cx == 8)
			return maxcx + 1;
		else
			return this->unconvertx(bx, cx);
}

int StaticMDN::findrowhead(int y)
{
	int x;
	x = this->findrowmax(y);
	if (x != (mincx - 1))
		return this->getcell(x, y);
	else
		return 0;
}

void StaticMDN::findtotalmax(int xoffset, int yoffset, int &x, int &y, int &mag)
{ // x,yoffset limit boundaries to search  Req'd for division.
  // +'ve offset reduces -'ve side (shift in positive direction
  // this way x,yoffset are xroot and yroot for division
	int miny, maxy, minx, maxx, cy, cxmax, testmag, bestx = mincx - 1,
		besty = mincy - 1, bestmag = 0;
	// initialize variables just outside lower limits of StaticMDN
	maxy = maxcy;
	miny = mincy;
	maxx = maxcx;
	minx = mincx;
	if (yoffset < 0)
		maxy += yoffset;
	else
		miny += yoffset;
	if (xoffset < 0)
		maxx += xoffset;
	else
		minx += xoffset;
	for (cy = miny; cy <= maxy; cy++)
	{
		cxmax = this->findrowmax(cy);
		if ((cxmax >= minx) && (cxmax <= maxx))
			if ((cxmax + cy) > (bestx + besty))
			{
				bestmag = this->getcell(cxmax, cy);
				bestx = cxmax;
				besty = cy;
			}
			else if ((cxmax + cy) == (bestx + besty))
			{
				testmag = this->getcell(cxmax, cy);
				if ((testmag > 0 ? testmag : -testmag) > 
					(bestmag > 0 ? bestmag : -bestmag))
				{
					bestmag = testmag;
					bestx = cxmax;
					besty = cy;
				}
			}
	}
	x = bestx;
	y = besty;
	mag = bestmag;
}

int StaticMDN::finddiagmax()
{
	int y, x, best;
	best = mincx + mincy - 1;
	for (y = mincy; y <= maxcy; y++)
	{
		x = this->findrowmax(y);
		if ((x  >= mincx) && (x + y > best))
			best = x + y;
	}
	return best;
}

int StaticMDN::finddiagmin()
{
	int y, x, blurst;
	blurst = maxcx + maxcy + 1;
	for (y = mincy; y <= maxcy; y++)
	{
		x = this->findrowmin(y);
		if ((x  <= maxcx) && (x + y < blurst))
			blurst = x + y;
	}
	return blurst;
}

void StaticMDN::display(int xmax, int xmin, int ymax, int ymin,
					    int cursorx, int cursory)
{//xmax and xmin not implemented
	int bymax, bymin, cymax, cymin, cyfrom, cyto, cy, by, bx,
		cursbx, cursby, curscx, curscy, count;
	bool showbottom = false;
	if ((ymax == maxcy) && (cursory != ymin) && (ymin != ymax))
	{
		ymin++;
		for (count = 0; count < 65; count++)
			printf("-");
		printf("\n");
	}
	if ((ymin == mincy) && (cursory != ymax) && (ymax != ymin))
	{
		ymax--;
		showbottom = true;
	}
	this->converty(ymax, bymax, cymax);
	this->converty(ymin, bymin, cymin);
	this->convertx(cursorx, cursbx, curscx);
	this->converty(cursory, cursby, curscy);
	for (by = bymax; by > (bymin - 1); by--)
	{
		if (by == bymin)
			cyfrom = cymin;
		else
			cyfrom = 0;
		if (by == bymax)
			cyto = cymax;
		else
			cyto = 7;
		for (cy = cyto; cy > (cyfrom - 1); cy--)
		{
			for (bx = 0; bx < 4; bx++)
			{
				if ((bx == cursbx) && (by == cursby) && (cy == curscy))
					cbBlock[bx][by].displayrow(cy, curscx);
				else
					cbBlock[bx][by].displayrow(cy, -1);
				if (bx == 1)
					printf( "|" );
			}
			//cout << endl;
				printf("\n");
		}
		if (by == 2)
		{
			for (bx = 0; bx < 65; bx++)
				printf("-"); //cout << "-";
			printf("\n"); //cout << endl;
		}
	}
	if (showbottom)
	{
		for (count = 0; count < 65; count++)
			printf("-");
		printf("\n");
	}
}

void StaticMDN::save( FILE * out )
{
	int bymax, bymin, cymax, cymin, cyfrom, cyto, cy, by, bx;
	this->converty(maxcy, bymax, cymax);
	this->converty(mincy, bymin, cymin);
	fprintf(out, "%i\n", base);
	for (by = bymax; by > (bymin - 1); by--)
	{
		if (by == bymin)
			cyfrom = cymin;
		else
			cyfrom = 0;
		if (by == bymax)
			cyto = cymax;
		else
			cyto = 7;
		for (cy = cyto; cy > (cyfrom - 1); cy--)
		{
			for (bx = 0; bx <= maxbx; bx++)
			{
				cbBlock[bx][by].writerow(cy, out);
				if (bx == 1)
					fprintf( out, "|" );
			}
			fprintf(out, "\n");
		}
		if (by == (maxby + 1) / 2)
		{
			for (bx = 0; bx < 65; bx++)
				fprintf(out, "-"); //cout << "-";
			fprintf(out, "\n"); //cout << endl;
		}
	}
}

int StaticMDN::load( FILE * in )
{
	int bymax, bymin, cymax, cymin, cyfrom, cyto, cy, by, bx,
		checkbase, feedback;
	char tempch;
	this->converty(maxcy, bymax, cymax);
	this->converty(mincy, bymin, cymin);
	fscanf(in, "%i", &checkbase);
	tempch = getc(in);
	for (by = bymax; by > (bymin - 1); by--)
	{
		if (by == bymin)
			cyfrom = cymin;
		else
			cyfrom = 0;
		if (by == bymax)
			cyto = cymax;
		else
			cyto = 7;
		for (cy = cyto; cy > (cyfrom - 1); cy--)
		{
			for (bx = 0; bx <= maxbx; bx++)
			{
				feedback = cbBlock[bx][by].readrow(cy, in);
				if (feedback == 1)
					return 1;
				if (bx == ((maxbx + 1) / 2 - 1))
				tempch = getc(in);	//fprintf( out, "|" );
				if (tempch == EOF)
					return 1;
			}
			tempch = getc(in); //fprintf(out, "\n");
			if (tempch == EOF)
					return 1;
		}
		if (by == (maxby + 1) / 2)
		{
			for (bx = 0; bx < 65; bx++)
			{
				tempch = getc(in); // fprintf(out, "-"); //cout << "-";
				if (tempch == EOF)
					return 1;
			}
			tempch = getc(in); //fprintf(out, "\n"); //cout << endl;
			if (tempch == EOF)
					return 1;
		}
	}
	return 0;
}

//Shifting operations - directly affect the MDN
void StaticMDN::pan(int xoffset, int yoffset) //shifts in zeros
{
	int count;
	if (xoffset < 0)
		for (count = 0; count > xoffset; count--)
			this->shiftleft();
	else if (xoffset > 0)
		for (count = 0; count < xoffset; count++)
			this->shiftright();
	if (yoffset < 0)
		for (count = 0; count > yoffset; count--)
			this->shiftdown();
	else if (yoffset > 0)
		for (count = 0; count < yoffset; count++)
			this->shiftup();
}

//Direct operations
void StaticMDN::addcell(int x, int y, int value)
{
	int bx, by, cx, cy;
	OverRow orRightCarry, orTopCarry;
	this->convertx(x, bx, cx);
	this->converty(y, by, cy);
	cbBlock[bx][by].addcell(cx, cy, value, orRightCarry, orTopCarry);
	this->cascade(bx, by, orRightCarry, orTopCarry);
}

void StaticMDN::addblock(int bx, int by, CellBlock &cbValue)
{ //xoffset and yoffset not included in paramteres, not implemented
	OverRow orRightCarry, orTopCarry;
	cbBlock[bx][by].addblock(0, 0, cbValue, orRightCarry, orTopCarry);
	this->cascade(bx, by, orRightCarry, orTopCarry);
}

void StaticMDN::addStaticMDN(StaticMDN &s32value)
{
	StaticMDN s32out(base);
	s32out.zero();
	int row, col, addme; //, thisxmin, thisxmax, thatxmin, thatxmax;
	for (row = mincy; row <= maxcy; row++)
	{
/* For some reason, these limits break  addStaticMDN... weird
		thisxmin = this->findrowmin(row);
		thatxmin = s32value.findrowmin(row);
		thisxmax = this->findrowmax(row);
		thatxmax = s32value.findrowmax(row);
		if (thisxmin > thatxmin)
			thisxmin = thatxmin;
		if (thisxmax < thatxmax)
			thisxmax = thatxmax;
		for (col = thisxmin; col <= thisxmax; col++)
*/
		for (col = mincx; col <= maxcx; col++)
		{
			addme = s32value.getcell(row, col) + this->getcell(row, col);
			s32out.addcell(row, col, addme);
		}
	}
	*this = s32out;

/* original code with suspected bug...
	int bx, by;
	CellBlock cbValue;
	for (bx = 0; bx < 4; bx++)
	{
		for (by = 0; by < 4; by++)
		{
			s32value.getblock(bx, by, cbValue);
			this->addblock(bx, by, cbValue);
		}
	}
*/
}

void StaticMDN::scalarmultiply(int value)
{
	StaticMDN s32out(base), s32temp(base);
	int cx, cy, cxmin, cxmax, newvalue;
	for (cy = mincy; cy <= maxcy; cy++)
	{
		cxmin = this->findrowmin(cy);
		cxmax = this->findrowmax(cy);
		for (cx = cxmin; cx <= cxmax; cx++)
		{
			s32temp.zero();
			newvalue = this->getcell(cx, cy);
			if (newvalue != 0)
			{
				newvalue = newvalue * value; // not -1 : we addcell to an empty s32
				s32temp.addcell(cx, cy, newvalue);
				s32out.addStaticMDN(s32temp);
			}
		}
	}
	*this = s32out;
/* Original code:
	int bx, by, count, ctempx, ctempy;
	OverRow orRight, orTop, orZero;
	StaticMDN s32temp(base);
	for (bx = 0; bx < 4; bx++)
		for (by = 0; by < 4; by++)
		{
/* This function contains the bug
 * if there is a carryover cascading across block boundaries
 * carryover'd amount will be multiplied again
			cbBlock[bx][by].scalarmultiply(value, orRight, orTop);
			this->cascade(bx, by, orRight, orTop);
			orRight = orZero;
			orTop = orZero;
		}
*/
}

void StaticMDN::multiplycell(int x, int y, int value)
{
	this->scalarmultiply(value);
	this->pan(x, y);
}

void StaticMDN::multiplyblock(int bx, int by, CellBlock &cbValue)
{
	StaticMDN s32temp(base), s32out(base);
	int cx, cy, x, y, value;
	s32out.zero();
	for (cx = 0; cx < 8; cx++)
	{
		for (cy = 0; cy < 8; cy++)
		{
			value = cbValue.getcell(cx, cy);
			x = this->unconvertx(bx, cx);
			y = this->unconverty(by, cy);
			s32temp = *this;
			s32temp.multiplycell(x, y, value);
			s32out.addStaticMDN(s32temp);
		}
	}
	*this = s32out;
}

void StaticMDN::multiplyStaticMDN(StaticMDN &s32value)
{
	StaticMDN s32out(base), s32temp(base);
	int cx, cy, cxmin, cxmax, newvalue;
	for (cy = mincy; cy <= maxcy; cy++)
	{
		cxmin = this->findrowmin(cy);
		cxmax = this->findrowmax(cy);
		for (cx = cxmin; cx <= cxmax; cx++)
		{
			s32temp = s32value;
			newvalue = this->getcell(cx, cy);
			if (newvalue != 0)
			{
				s32temp.multiplycell(cx, cy, newvalue);
				s32out.addStaticMDN(s32temp);
			}
		}
	}
	*this = s32out;
}
/* Original, inefficient code (multiplyStaticMDN):
{
	int bx, by;
	CellBlock cbValue;
	StaticMDN s32temp(base), s32out(base);
	s32out.zero();
	for (bx = 0; bx < 4; bx++)
	{
		for (by = 0; by < 4; by++)
		{
			s32temp = *this;
			s32value.getblock(bx, by, cbValue);
			s32temp.multiplyblock(bx, by, cbValue);
			s32out.addStaticMDN(s32temp);
		}
	}
	*this = s32out;
}
*/

int StaticMDN::dividebruteforce(int maxitterations, int leftdivide,
								StaticMDN &s32value)
{	//return -1 if maxitterations exceeded
	//return -2 if divide by zero
	// a = b / c
	// a = this when done, b = this, c = s32value
	//
	// Trial:
	//	c x a' = p; p - b = r
	//	a' - trial divisor
	//	p - trial product
	//	r - remainder
	//
	// The brute force division algorithm.
	// Takes forever, but high success rate.
	//  
	// 1. Calculate remainder: r = p - b, and its magnitude
	//    Initially r will be negative b
	// 2. For each of the 32 x 32 digits of p, individually try
	//    all possible alternate values, and calculate the
	//    subsequent remainder, magnitude
	// 3. Make the change that produces the minimum remainder
	//	  magnitude.  For ties use highest x+y, then L / R
	// 4. Remember the last 10 p's and if repeat, halt.
	return -1;
}

int StaticMDN::divideprimitive(int maxitterations, int leftdivide,
							   StaticMDN &s32value)
{
	// Return values
	// 0 - successfull
	// -1 - exceed maxitterations
	// -2 - division by zero
	// a = b / c
	// a = this when done, b = this, c = s32value
	//
	// Trial:
	//	c x a' = p; p - b = r
	//	a' - trial divisor
	//	p - trial product
	//	r - remainder
	//
	// Primitive division algorithm
	// 100% success for primitive numbers
	// Unlikely to solve non-primitive numbers
	// Fast
	//
	// 1. Assume b and c are primitive numbers
	// 2. Take x or y axis number (depending on left divide)
	// 3. Divide by x or y axis of c
	// 4. Move up row by row, using x or y axis from c

	return -1;
}

int StaticMDN::divideintoStaticMDN(int maxitterations, int leftdivide,
								   StaticMDN &s32value, int rootx, int rooty)
{	// return -1 if maxitterations exceeded
	// return -2 if division by zero
	// leftdivide == 1 for left division, != 1 for right.
	// a = b/c
	// a = this when done; b = s32value; c = this
	// Trial:
	//	c x a' = p; p - b = r
	//	a' - trial divisor
	//	p - trial product
	//	r - remainder

	int remaxx, remaxy, remaxmag, rootmag, newvalue, itterations = 0;
	StaticMDN s32remainder(base), s32trialdivisor(base), s32that(base);
	int temp;
	rootmag = this->getcell(rootx, rooty);

	s32that = s32value;
	s32that.scalarmultiply(-1);
	s32remainder = s32that;

	while (itterations < maxitterations)
	{
		// find max digit in remainder
			// Note - offsets will vary depending on carryover
		itterations++;

		printf("%i ", itterations);
		//printf("%i: Remainder\n", itterations);
		//s32remainder.display(0,0,9,-9,0,0);
		//scanf("%i", &temp);

		s32remainder.findtotalmax(rootx, rooty, remaxx, remaxy, remaxmag);

		if ((remaxmag > 0 ? remaxmag : -remaxmag) <
				(rootmag > 0 ? rootmag : -rootmag))
			if (leftdivide == 1)
				s32remainder.findtotalmax(rootx + 1, rooty, remaxx, remaxy, remaxmag);
			else
				s32remainder.findtotalmax(rootx, rooty + 1, remaxx, remaxy, remaxmag);
		// calculate next digit, add into trialdivisor
			// Need to identify left vs right
		if (remaxmag != 0)
		{
			if ((remaxmag > 0 ? remaxmag : -remaxmag) <
				(rootmag > 0 ? rootmag : -rootmag))
			{
				newvalue = - (remaxmag * base) / rootmag;
				if (leftdivide == 1)
				{
					s32trialdivisor.addcell(remaxx - rootx - 1, remaxy - rooty, newvalue);
					//printf("1 New value: %i at (%i, %i)\n", newvalue, remaxx - rootx - 1, remaxy - rooty);
				}
				else
				{
					s32trialdivisor.addcell(remaxx - rootx, remaxy - rooty - 1, newvalue);
					//printf("2 New value: %i at (%i, %i)\n", newvalue, remaxx - rootx, remaxy - rooty - 1);
				}
			}
			else
			{
				newvalue = - remaxmag / rootmag;
				s32trialdivisor.addcell(remaxx - rootx, remaxy - rooty, newvalue);
				//printf("rootmag: %i at (%i, %i), remaxmag: %i at (%i, %i)", rootmag, rootx, rooty, remaxmag, remaxx, remaxy);
				//printf("3 New value: %i at (%i, %i)\n", newvalue, remaxx - rootx, remaxy - rooty);
			}

			//printf("%i: Trial divisor\n", itterations);
			//s32trialdivisor.display(0,0,9,-9,0,0);
			//scanf("%i", &temp);

			// multiply: product = trialdivisor x this
			s32remainder = s32trialdivisor;
			s32remainder.TCOall();
			s32remainder.multiplyStaticMDN(*this);
			s32remainder.TCOall();

			// subtract: remainder = result - that (s32value)
				// that has been initialized to be negative
			s32remainder.addStaticMDN(s32that);
		}
		// exit conditions
		else // remaxmag == 0
		{
			if (itterations == 1) // didn't begin, div by zero
			{
				printf("Division by zero\n"); //error handling &&
				return -2;
			}
			else // division successful
			{
				*this = s32trialdivisor;
				return 0;
			}

		}
	}
	printf("Exceeded max itterations\n");
	return -1;
}

void StaticMDN::ncarryover(int x, int y, int value)
{
	//Blind n-carryover
	this->addcell(x, y, -value * base);
	if (x < maxcx)
		this->addcell(x + 1, y, value);
	else
	{
		//cout << "Carryover - overflow on right side." << endl;
		printf("Carryover - overflow on right side.\n");
		//Error handling
	}
	if (y < maxcy)
		this->addcell(x, y + 1, value);
	else
	{
		//cout << "Carryover - overflow on top." << endl;
		printf("Carryover - overflow on top.\n");
		//Error handling
	}
}

void StaticMDN::TCOcheck(int x, int y)
{
	//Trivial carryover check
	// - Does not check for greater than base carryovers ( cell > |base| )
//Negative carryover: (-base < cell < 0) && (rowhead > 0) && (colhead > 0)
//Negative carryover: (0 > -cell > base) && (-rowhead < 0) && (-colhead < 0)
//Positive carryover: (0 < cell < base) && (rowhead < 0) && (colhead < 0)
//Negative carryover operation: cell + base, cocell - 1
//Positive carryover operation: cell - base, cocell + 1
//Conditions: (0 < value * cell < value * base) &&
//	(value * rowhead < 0) && (value * colhead < 0)

	int cell, value, rowhead, colhead;
	cell = this->getcell(x, y);
	if (cell < 0)
		value = -1;
	else if (cell > 0)
		value = 1;
	rowhead = this->findrowhead(y);
	colhead = this->findcolhead(x);
	if ((value * cell > 0) && (value * cell < base) &&
		(value * rowhead < 0) && (value * colhead < 0))
	{
		this->ncarryover(x, y, value);
	}
}

void StaticMDN::TCOall()
{
	int x, y, rowmax, rowmin;
	for (y = mincy; y <= maxcy; y++)
	{
		rowmax = this->findrowmax(y);
		rowmin = this->findrowmin(y);
		for (x = rowmin; x <= rowmax; x++)
		{
			this->TCOcheck(x, y);
		}
	}
}

void StaticMDN::TCOx()
{
	//performs all carryovers such that numbers contain consistent
	//signs along the x direction
	int x, y, rowmax, rowmin, topvalue, cell;
	for (y = mincy; y <= maxcy; y++)
	{
		rowmax = this->findrowmax(y);
		rowmin = this->findrowmin(y);
		if (rowmax >= mincx)
		{
			topvalue = this->getcell(rowmax, y);
			if (topvalue < 0)
				topvalue = -1;
			else
				topvalue = 1;
			for (x = rowmin; x <= rowmax; x++)
			{
				cell = this->getcell(x, y);
				if ((cell * topvalue) < 0)
					this->ncarryover(x, y, -topvalue);
			}
		}
	}
}

void StaticMDN::TCOy()
{
	//performs all carryovers such that numbers contain consistent
	//signs along the y direction
	int x, y, colmax, colmin, topvalue, cell;
	for (x = mincx; x <= maxcx; x++)
	{
		colmax = this->findcolmax(x);
		colmin = this->findcolmin(x);
		if (colmax >= mincy)
		{
			topvalue = this->getcell(x, colmax);
			if (topvalue < 0)
				topvalue = -1;
			else
				topvalue = 1;
			for (y = colmin; y <= colmax; y++)
			{
				cell = this->getcell(x, y);
				if (cell * topvalue < 0)
					this->ncarryover(x, y, -topvalue);
			}
		}
	}
}



double StaticMDN::magnitude(int direction, bool absolute)
{
	//Finds the magnitude of a number
	//direction
	//  0: none
	//	1: xdirection only
	//	2: ydirection only
	//	3: both summed

	bool done = false;
	int diagmax, diagmin, xy, xmax, xmin, x, diagsum, cell;
	double multiplier, magnitude = 0;
	StaticMDN s32temp(base);
	s32temp.zero();
	s32temp.addStaticMDN(*this);
	while (!done)
	{
		if (direction == 3 || direction == 1)
			s32temp.TCOx();
		if (direction == 2)
			s32temp.TCOy();
		diagmax = s32temp.finddiagmax();
		diagmin = s32temp.finddiagmin();
		if (diagmax >= (mincx + mincy))
		{
			multiplier = 1;
			if (diagmax < 0)
				for (x = -1; x >= diagmax; x--)
					multiplier = multiplier / base;
			else if (diagmax > 0)
				for (x = 1; x <= diagmax; x++)
					multiplier = multiplier * base;
			for (xy = diagmax; xy >= diagmin; xy--) //summing for loop
			{
				//diagonal limits
				//	xmin = xy-maxcy : xy >= maxcy + mincx
				//	xmin = mincx : xy < maxcy + mincx
				//	xmax = maxcx : xy >= maxcx + mincy
				//	xmax = xy - mincy : xy < maxcx + mincy
				if (xy >= maxcy + mincx)
					xmin = xy - maxcy;
				else
					xmin = mincx;
				if (xy >= maxcx + mincy)
					xmax = maxcx;
				else
					xmax = xy - mincy;
				diagsum = 0;
				for (x = xmin; x <= xmax; x++)
				{
					cell = s32temp.getcell(x, xy - x);
					if ((absolute) && (cell < 0))
						cell = -cell;
					diagsum = diagsum + cell;
				}
				magnitude = magnitude + diagsum * multiplier;
				multiplier = multiplier / base;				
			}
		}
		done = true;
		if (direction == 3)
		{
			direction = 2;
			done = false;
		}
	}
	return magnitude;
}

// *******************************
// *** PRIVATE FUNCTIONS BELOW ***
// *******************************


void StaticMDN::convert(int coordin, int & bout, int & cout)
{ //convert and unconvert force s32 to be square.  Need to split into
  // convertx and converty...
//0001020304050607 0809101112131415 1617181920212223 2425262728293031
//0001020304050607 1011121314151617 2021222324252627 3031323334353637
	coordin -= mincx;
	bout = coordin / 8;
	cout = coordin % 8;	
}

void StaticMDN::convertx(int coordin, int & bout, int & cout)
{ //convert and unconvert force s32 to be square.  Need to split into
  // convertx and converty...
//0001020304050607 0809101112131415 1617181920212223 2425262728293031
//0001020304050607 1011121314151617 2021222324252627 3031323334353637
	coordin -= mincx;
	bout = coordin / 8;
	cout = coordin % 8;	
}

void StaticMDN::converty(int coordin, int & bout, int & cout)
{ //convert and unconvert force s32 to be square.  Need to split into
  // convertx and converty...
//0001020304050607 0809101112131415 1617181920212223 2425262728293031
//0001020304050607 1011121314151617 2021222324252627 3031323334353637
	coordin -= mincy;
	bout = coordin / 8;
	cout = coordin % 8;	
}

int StaticMDN::unconvert(int bin, int cin)
{
	return (bin * 8) + cin + mincx;
}

int StaticMDN::unconvertx(int bin, int cin)
{
	return (bin * 8) + cin + mincx;
}

int StaticMDN::unconverty(int bin, int cin)
{
	return (bin * 8) + cin + mincy;
}

//Private functions
void StaticMDN::addrowcol(int bx, int by,
	OverRow & orRightCarryOver, OverRow & orTopCarryOver)
{
	OverRow orTempTopCol, orTempRightCol, orTempTopRow, orTempRightRow;
	cbBlock[bx][by].addrow(0, 0, orTopCarryOver, orTempRightRow,
		orTempTopRow);
	cbBlock[bx][by].addcol(0, 0, orRightCarryOver, orTempRightCol,
		orTempTopCol);
	orRightCarryOver = (orTempRightRow + orTempRightCol);
	orTopCarryOver = (orTempTopRow + orTempTopCol);
}

void StaticMDN::cascade(int bx, int by, OverRow &orRight,
	OverRow &orTop)
{ // cascade is statically linked to an s32, need dynamic memory allocation
	bool colsdone = false;
	int initialrow;
	OverRow orRightCarry[4], orTopCarry, orTemp, orZero;
	orTopCarry = orTop;
	orRightCarry[by] = orRight;
	initialrow = by;
	while ((bx < 4) && (colsdone == false))
	{
		colsdone = true;
		while (by < 3)
		{
			by++;
			this->addrowcol(bx, by, orRightCarry[by], orTopCarry);
			if (orRightCarry[by]!= orZero)
				colsdone = false;
		}
		if (orTopCarry != orZero)
		{
			//cout << "Y axis overflow" << endl;
			printf("Y axis overflow\n");
			//Error handling
		}
		if (orRightCarry[initialrow] != orZero) //Only added because this is missed on first column of blocks
			colsdone = false;
		bx++;
		by = initialrow - 1;
	}
	if (colsdone == false)
	{
		//cout << "X axis overflow" << endl;
		printf("X axis overflow\n");
		//Error handling
	}
}

void StaticMDN::shiftright()
{ // need dynamic memory allocation here too
	bool shiftoff = false;
	int bx, by;
	CellRow crHandoff[4], crZero;
	for (bx = 0; bx < 4; bx++)
		for (by = 0; by < 4; by++)
			cbBlock[bx][by].shiftright(crHandoff[by]);
	for (by = 0; by < 4; by++)
		if (crHandoff[by] != crZero)
			shiftoff = true;
	if (shiftoff == true)
		printf("Digits shifted off the right\n"); //cout << "Digits shifted off the right" << endl;
}

void StaticMDN::shiftleft()
{
	bool shiftoff = false;
	int bx, by;
	CellRow crHandoff[4], crZero;
	for (bx = 3; bx > -1; bx--)
		for (by = 0; by < 4; by++)
			cbBlock[bx][by].shiftleft(crHandoff[by]);
	for (by = 0; by < 4; by++)
		if (crHandoff[by] != crZero)
			shiftoff = true;
	if (shiftoff == true)
		printf("Digits shifted off the left\n"); //cout << "Digits shifted off the left" << endl;
}

void StaticMDN::shiftup()
{
	bool shiftoff = false;
	int bx, by;
	CellRow crHandoff[4], crZero;
	for (by = 0; by < 4; by++)
		for (bx = 0; bx < 4; bx++)
			cbBlock[bx][by].shiftup(crHandoff[bx]);
	for (bx = 0; bx < 4; bx++)
		if (crHandoff[bx] != crZero)
			shiftoff = true;
	if (shiftoff == true)
		printf("Digits shifted off the top\n"); //cout << "Digits shifted off the top" << endl;
}

void StaticMDN::shiftdown()
{
	bool shiftoff = false;
	int bx, by;
	CellRow crHandoff[4], crZero;
	for (by = 3; by > -1; by--)
		for (bx = 0; bx < 4; bx++)
			cbBlock[bx][by].shiftdown(crHandoff[bx]);
	for (bx = 0; bx < 4; bx++)
		if (crHandoff[bx] != crZero)
			shiftoff = true;
	if (shiftoff == true)
		printf("Digits shifted off the bottom\n"); //cout << "Digits shifted off the bottom" << endl;
}
