dot :: [Double] -> [Double] -> Double
dot a b = sum (zipWith (*) a b)

main :: IO ()
main = do
  let x  = [1.0, 2.0]
      w1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]]
      w2 = [0.7, 0.8, 0.9]
      h  = map (max 0 . dot x) w1          -- ReLU
      z  = dot w2 h
  putStrLn (showFFloat4 (1 / (1 + exp (-z))))
  where showFFloat4 v = let r = fromIntegral (round (v * 10000)) / 10000 :: Double in show r
