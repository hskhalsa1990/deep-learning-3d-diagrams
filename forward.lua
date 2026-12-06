local x  = {1.0, 2.0}
local w1 = {{0.1, 0.2}, {0.3, 0.4}, {0.5, 0.6}}
local w2 = {0.7, 0.8, 0.9}

local function dot(a, b)
  local s = 0
  for i = 1, #a do s = s + a[i] * b[i] end
  return s
end

local h = {}
for i, row in ipairs(w1) do h[i] = math.max(0, dot(row, x)) end   -- ReLU
local z = dot(w2, h)
print(string.format("%.4f", 1 / (1 + math.exp(-z))))
