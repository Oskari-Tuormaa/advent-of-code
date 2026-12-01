local nmap = require("config.utils").nmap

nmap("<leader>W", function()
    vim.cmd([[ belowright vs term://bash -c 'fd \| entr -cs \"python %\"' ]])
end)
