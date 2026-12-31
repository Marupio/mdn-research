/* CellBlock
 - Created ?
 - Tested after 2004-06-13 - dave approved
 - An array of 8 cellrow structures with data access functions
 - Includes operations & carryovers
 */

//#include "CellRow.h"
#include <conio.h> //debug
#include "OverRow.h"

class CellBlock
{
public:
//Constructors / destructors
	CellBlock();
	CellBlock(int base);
//Properties
	int getbase();
	void setbase(int newbase);
//Reading / editting
	int getcell(int x, int y);
	void putcell(int x, int y, int NewVal);
	void getrow(int y, CellRow & crOut);
	void getrow(int y, OverRow & orOut);
	void getrow(int y, int out[8]);
	void putrow(int y, CellRow & crIn);
	void putrow(int y, OverRow & orIn);
	void putrow(int y, int in[8]);
	void getcol(int x, CellRow & crOut);
	void getcol(int x, OverRow & orOut);
	void getcol(int x, int out[8]);
	void putcol(int x, CellRow & crIn);
	void putcol(int x, OverRow & orIn);
	void putcol(int x, int in[8]);
	void zero();
	void display();
	void displayrow(int y, int cursorx);
	void writerow(int row, FILE * out);
	int readrow(int row, FILE * in);
//Ancilliary functions
	int findcolmax(int x);
	int findcolmin(int x);
	int findcolhead(int x);
	int findrowmax(int y);
	int findrowmin(int y);
	int findrowhead(int y);
//Shifting operations - directly affect the cell block
	void shiftright(CellRow &crInOut);
	void shiftleft(CellRow &crInOut);
	void shiftup(CellRow &crInOut);
	void shiftdown(CellRow &crInOut);
	//void pan(int xmove, int ymove); //Shifts in zeros
//Direct operations - operations that change the object
	void addcell(int x, int y, int value, OverRow &orCarryOverRight, OverRow &orCarryOverTop);
	void addrow(int xoffset, int y, OverRow & orValue, OverRow &orCarryOverRight, OverRow &orCarryOverTop);
	void addcol(int x, int yoffset, OverRow &orValue, OverRow &orCarryOverRight, OverRow &orCarryOverTop);
	void addblock(int xoffset, int yoffset, CellBlock &cbValue, OverRow &orCarryOverRight, OverRow &orCarryOverTop);
	void scalarmultiply(int value, OverRow &orCarryOverRight, OverRow &orCarryOverTop);
	//void multiplycell(int x, int y, int value, OverRow &orCarryOverRight, OverRow &orCarryOverTop);
	//void multiplyrow(int xoffset, int y, , OverRow &orCarryOverRight, OverRow &orCarryOverTop);
	//void multiplycol(int x, int yoffset, , OverRow &orCarryOverRight, OverRow &orCarryOverTop);
	//void multiplyblock(int xoffset, int yoffset, CellBlock &cbValue, OverRow &orCarryOverRight, OverRow &orCarryOverTop);
	//Multiply operations handled by block parent
//Indirect operations - operations that return changed objects
	//All operator overloads

private:
	int base;
	CellRow crRows[8];

};
