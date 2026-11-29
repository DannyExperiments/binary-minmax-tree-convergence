import Std

namespace BinaryMinMax

def half : Rat := 1/2
def mean (a b : Rat) : Rat := (a+b)*half
def minimumCDF (a b : Rat) : Rat := 1-(1-mean a b)^2
def flux (a b : Rat) : Rat := (mean a b)^2-a

theorem min_flux (a b : Rat) : minimumCDF a b = b-flux a b := by
  unfold minimumCDF flux mean half
  grind

theorem square_difference (a b u v : Rat) :
    (mean u v)^2-(mean a b)^2 =
    ((u+v+a+b)*(1/4))*((u-a)+(v-b)) := by
  unfold mean half
  grind

theorem flux_step (a b d : Rat) :
    let u := minimumCDF a b
    let v := minimumCDF b d
    let c := (b+d+u+v)*(1/4)
    (mean u v)^2-b = (1-c)*flux b d-c*flux a b := by
  dsimp only
  have e := square_difference b d (minimumCDF a b) (minimumCDF b d)
  have h := min_flux a b
  have k := min_flux b d
  unfold flux at *
  grind

#print axioms flux_step
end BinaryMinMax
