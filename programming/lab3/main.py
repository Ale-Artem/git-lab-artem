xs = [3, 6, 8, 10]
ys = [2, 4, 5, 7]

ln_x = min(xs[0], xs[1])
ln_y = min(ys[0], ys[1])

pv_x = max(xs[2], xs[3])
pv_y = max(ys[2], ys[3])

print(f"левый нижний {ln_x} {ln_y}\nПравый верхний {pv_x} {pv_y}")