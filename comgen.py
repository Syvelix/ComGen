from dataclasses import dataclass
import json

@dataclass 
class Selectors:
    selectors: tuple
    selectortips: tuple

    gamemodes: tuple
    sort: tuple

class V26_3:
    Version = '26.3'
    def __init__(self):
        with open(f'itemlists/itemlist_{V26_3.Version}.json') as file:
            self.itemlist = tuple(sorted(json.loads(file.read())))
        self.selectors = Selectors(
            ('@p',
            '@a',
            '@r',
            '@s',
            '@e'),
            ('Nearest player',
                'All players',
                'Random player',
                'Self',
                'All entities'
            ),
            ('survival',
             'creative',
             'adventure',
             'spectator'),
            ('default',
             'nearest',
             'furthest',
             'random',
             'arbitrary')
        )
        self.commandlist = tuple([
            'give']
        )
        self.enchantments_je = tuple([
            'aqua_affinity'
            'bane_of_arthropods', 
            'blast_protection', 
            'breach', 
            'channeling', 
            'binding_curse', 
            'vanishing_curse', 
            'density', 
            'depth_strider', 
            'efficiency', 
            'feather_falling', 
            'fire_aspect', 
            'fire_protection', 
            'flame', 
            'fortune', 
            'frost_walker', 
            'impaling', 
            'infinity', 
            'knockback', 
            'looting', 
            'loyalty', 
            'luck_of_the_sea', 
            'lunge', 
            'lure', 
            'mending', 
            'multishot', 
            'piercing', 
            'power', 
            'projectile_protection', 
            'protection', 
            'punch', 
            'quick_charge', 
            'respiration', 
            'riptide', 
            'sharpness', 
            'silk_touch', 
            'smite', 
            'soul_speed', 
            'sweeping_edge', 
            'swift_sneak', 
            'thorns', 
            'unbreaking', 
            'wind_burst'])
        self.enchantments_be = tuple([
            'aqua_affinity'
            'bane_of_arthropods', 
            'blast_protection', 
            'breach', 
            'channeling', 
            'binding', 
            'vanishing', 
            'density', 
            'depth_strider', 
            'efficiency', 
            'feather_falling', 
            'fire_aspect', 
            'fire_protection', 
            'flame', 
            'fortune', 
            'frost_walker', 
            'impaling', 
            'infinity', 
            'knockback', 
            'looting', 
            'loyalty', 
            'luck_of_the_sea', 
            'lunge', 
            'lure', 
            'mending', 
            'multishot', 
            'piercing', 
            'power', 
            'projectile_protection', 
            'protection', 
            'punch', 
            'quick_charge', 
            'respiration', 
            'riptide', 
            'sharpness', 
            'silk_touch', 
            'smite', 
            'soul_speed', 
            'sweeping_edge', 
            'swift_sneak', 
            'thorns', 
            'unbreaking', 
            'wind_burst'])
        self.commands_syntax = {'give':'/give TARGET PREFIX:ITEM[ENCHANTS]'}


class CoolTools():
    @staticmethod
    def list_to_str(listy):
        listy = list(listy)
        listr = '\n'
        for i in range(0, len(listy)):
            listr += f'{i + 1}. {listy[i]}\n'
        return listr

    @staticmethod
    def desc_list_to_str(names, descs):
        names, descs = list(names), list(descs)
        listr = '\n'
        for name, desc in zip(names, descs):
            listr += f'{names.index(name) + 1}. {name} - {desc}\n'
        return listr

    @staticmethod
    def is_num(numstr:str, flsout = True):
        try:
            float(numstr)
            return True
        except:
            if flsout:
                CoolTools.falseout(numstr)
            return False

    @staticmethod
    def falseout(value):
        print(f'Bad value "{value}"')
        

class ComGen():
    def __init__(self):
        self.versionlist = [V26_3]
        self.versionpick()
        self.selector = self.version.selectors.selectors[0]
        self.commandpick()
        self.enchantmnents = list()
        self.prefix = 'minecraft'

    def versionpick(self):
        print(CoolTools.list_to_str([el.Version for el in self.versionlist]))
        
        temp = False
        while not temp:
            pick = input('Pick a version\t')
            temp = CoolTools.is_num(pick)
            if temp:
                pick = int(pick)
                if pick not in range(1, len(self.versionlist) + 1):
                    CoolTools.falseout(pick)
                    temp = False
        
        self.version = self.versionlist[pick - 1]()
        print(f'Minecraft v{self.version.Version} was picked')

    def commandpick(self):
        print(CoolTools.list_to_str(self.version.commandlist))

        temp = False
        while not temp:
            pick = input('Pick a command\t')
            temp = CoolTools.is_num(pick)
            if temp:
                pick = int(pick)
                if pick not in range(1, len(self.version.commandlist) + 1):
                    CoolTools.falseout(pick)
                    temp = False
        
        self.command = self.version.commandlist[pick - 1]
        print(f'Now working with {self.command}')

    def targetpick(self, layer):
        match layer:
            case 1:
                print(CoolTools.desc_list_to_str(self.version.selectors.selectors, self.version.selectors.selectortips))

                pick = input("Pick a selector or type target's name\t")
                if CoolTools.is_num(pick):
                    if int(pick) in range(1, len(self.version.selectors.selectors) + 1):
                        self.selector = self.version.selectors.selectors[int(pick) - 1]
                        return print(f'Target is now {self.selector}')
                
                self.selector = pick
                print(f'Target is now {self.selector}')

    def itempick(self):
        print(CoolTools.list_to_str(self.version.itemlist))

        temp = False
        while not temp:
            pick = input('Pick an item or enter its name\t')
            temp = CoolTools.is_num(pick)

            if temp:
                pick = int(pick)
                if pick not in range(1, len(self.version.itemlist) + 1):
                    CoolTools.falseout(pick)
                    temp = False
                else:
                    self.item = self.version.itemlist[int(pick - 1)]            
            else:
                if pick in self.version.itemlist:
                    self.item = pick
                    temp = True
        
        print(f'{self.item} is now selected')

    def gen(self):
        command = self.version.commands_syntax[self.command].replace('TARGET', self.selector).replace('ITEM', self.item).replace('PREFIX', self.prefix)

        if self.enchantmnents:
            command = command.replace('ENCHANTS', f'enchantments={{{self.enchantmnents}}}')
        else:
            command = command.replace('ENCHANTS', '')

        if command.endswith('[]'):
            command = command[:-2]

        print('\nCommand:')
        input(command)


comgen = ComGen()
comgen.itempick()
comgen.targetpick(1)
comgen.gen()
