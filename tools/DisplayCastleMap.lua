
local P = {}
DisplayCastleMap = P

P.colors = {
    "#7F000000",
    "#FF0000FF",
    "#FF002858",
    "#FF101810",
    "#FFF80000",
    "#FFF88000",
    "#FFCC7400",
    "#FFFF1A57",
    "#FFE600B8",
    "#FF008099",
    "#FFF25D0D",
    "#FF00b300",
    "#FF666666",
    "#FF036333",
    "#FFC0C0C0",
    "#FF009DFF",
}

P.text = function(__col, __row, __message, __color)
    local font_height = 12
    local font_width = 8
    if __color == nil then
        __color = 0xff999999
    end
    local x = font_width * (__col + 0.5)
    local y = font_height * (__row + 0.5)
    P.canvas.DrawText(x, y, __message, __color, 0xff000000, font_height)
end

P.draw = function()
    for i = 1, 128 do
        local row = math.random(1,256)
        local col = math.random(1,128)
        local byte = P.raw_data[128 * (row - 1) + col]
        local left_color_index = 1 + byte % 16
        local right_color_index = 1 + math.floor(byte / 16)
        local x0 = P.scale * ((2 * col + 0) + 0)
        local x1 = P.scale * ((2 * col + 0) + 1)
        local y0 = P.scale * ((row) + 0)
        P.canvas.DrawRectangle(x0, y0, P.scale, P.scale, P.colors[left_color_index], P.colors[left_color_index])
        P.canvas.DrawRectangle(x1, y0, P.scale, P.scale, P.colors[right_color_index], P.colors[right_color_index])
    end
    P.canvas.Refresh()
end

P.update = function()
    P.raw_data = mainmemory.read_bytes_as_array(0x1E0802, 128 * 256)
end

event.unregisterbyname("DisplayCastleMap__update")
event.onframeend(P.update, "DisplayCastleMap__update")

gui.defaultBackground(0xffff0000)
P.scale = 2
P.cursor = 0
P.raw_data = {}
for i = 1, 256 * 128 do
    P.raw_data[i] = 0
end
P.canvas_width = P.scale * (256 + 3)
P.canvas_height = P.scale * (256 + 3)
P.canvas = gui.createcanvas(P.canvas_width, P.canvas_height, P.scale * 4, P.scale * 4)
P.canvas.SetTitle("DisplayCastleMap")

P.update()
while true do
    emu.yield()
    P.draw()
end