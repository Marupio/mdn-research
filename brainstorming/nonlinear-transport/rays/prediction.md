# Before simulation

At every site, hold the first copy arriving along each axis. Forward all
later copies along their arrival axis. Close the site once its two parents
have closed and all their deliveries have arrived. With two held copies,
send both toward the larger input on even totals, split ties, and keep one
digit while sending the other toward the larger input on odd totals. With
one held copy retain parity and send the rest straight.

I predict that when unequal even pulses meet they leave a pair of adjacent
successor digits, the stronger pulse recovers its original size and the
weaker loses two. In an array of crossings with at least one blank lane
between parallel rays and every X beam stronger than every Y beam, each
Y beam of 2b copies leaves exactly min(b, number of X beams) such pairs.
Two copies in reserve per site should be necessary and sufficient even
when outputs must be independent of delivery order after closure.
