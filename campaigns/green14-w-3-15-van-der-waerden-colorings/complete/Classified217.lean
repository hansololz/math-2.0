import Coverage217
import AD0
import AD00
import AD000
import AD0000
import AE00000
import AE00001
import AD0001
import AE00010
import AE00011
import AD001
import AD0010
import AE00100
import AE00101
import AE00110
import AD01
import AD0100
import AE01000
import AE01001
import AE01100
import AD1
import AD10
import AD100
import AD1000
import AE10000

namespace W217

theorem classified (c : Nat → Bool) (hr : NoRedTriples c) (hb : NoBlueRuns c) :
    Listed catalogue c ∨ Listed catalogue (flip c) :=
  coverage AD0 AD00 AD000 AD0000 AE00000 AE00001 AD0001 AE00010 AE00011 AD001 AD0010 AE00100 AE00101 AE00110 AD01 AD0100 AE01000 AE01001 AE01100 AD1 AD10 AD100 AD1000 AE10000 c hr hb

#print classified
#print axioms classified
end W217
